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

## 7. Completion of the two-high ordinary realization theorem by punctured co-volume

This addition closes exactly the residual 31 support classes left open in Theorem 3.3 and Section 6. The previous text is retained unchanged as a historical statement of the earlier proof boundary. The argument also gives a general sufficient condition for ordinary realization by removing hypothetical flat cells from the co-volume functional. It is a mathematical proof using the existing protected local angle formulas and the classical extended co-volume theory; no new Lean proof of the assembled variational argument is asserted.

**Definition 7.1 (Small cube and exact endpoint angle).** Let $b=\operatorname{arcosh}(2)$ and $\theta=\arccos(7/9)$. In the actual selected-edge frame, write the six hyperbolic cosine coordinates as $(r,y,z,o,v,w)$, with $o$ opposite $r$. The raw selected cosine is

$$
\begin{aligned}
N&=yz+vw+r(yv+zw)-(r^2-1)o,\\
R&=2ryw+r^2+y^2+w^2-1,\\
S&=2rzv+r^2+z^2+v^2-1,\\
c&=\frac{N}{\sqrt{R}\sqrt{S}}.
\end{aligned}
$$

The extended angle is arccosine of $c$ clipped into $[-1,1]$.

**Lemma 7.2 (Positive cube and boundary angle barrier).** If all six local cosine coordinates belong to $[1,2]$, the selected extended angle is zero at $r=1$ and is at least $\theta>\pi/5$ at $r=2$. If all six coordinates belong to $(1,2]$ then the tetrahedron is genuine (ordinary).

**Proof.** Both radicands are positive on this closed cube. At $r=1$, direct substitution gives

$$
N=(y+w)(z+v),\qquad R=(y+w)^2,\qquad S=(z+v)^2.
$$

It follows that $c=1$ and the angle is zero. At $r=2$, use the existing mixed-coordinate comparison theorem: holding the selected coordinate fixed, on $[1,2]^6$ the raw cosine is nondecreasing in the four adjacent coordinates $y,z,v,w$ and nonincreasing in the opposite coordinate $o$. The upper endpoint is therefore

$$
c(2,y,z,o,v,w)\le c(2,2,2,1,2,2)=\frac{21}{27}=\frac79.
$$

Clipping and monotonicity of arccosine give the required lower angle. The strict comparison with $\pi/5$ is exact:

$$
\cos(\pi/5)=\frac{1+\sqrt5}{4}>\frac79,
$$

because $5\cdot81>19^2$. No numerical approximation to $\pi$ is required.

To prove genuineness inside the positive cube, use the original numerator and the coordinate bounds:

$$
N\ge2+2r-2(r^2-1)=2(2-r)(r+1)\ge0.
$$

This inequality holds for every selected-edge frame. Thus all six raw cosines are nonnegative. The positive-length classification into genuine tetrahedra and flat sectors excludes the latter, as every flat sector has two opposite raw cosines at most $-1$.

**Theorem 7.3 (Exact small-box inverse on any finite incidence family).** Let $A$ be a finite nonempty set of owners, and let $\mathcal S$ be a finite family of six-slot tetrahedral incidence lists in $A$. Repeated owners within a list are permitted. Denote by $m_e\ge1$ the number of occurrences of each owner $e$ in the family. For every target vector $t$ satisfying

$$
0<t_e<m_e\theta\qquad(e\in A),
$$

there exists exactly one positive critical point of

$$
E_{\mathcal S,t}(L)=\sum_{\sigma\in\mathcal S}
\operatorname{cov}(R_\sigma L)-\sum_{e\in A}t_eL_e,
$$

where $R_\sigma$ is the literal local restriction and $\operatorname{cov}$ the extended hyperideal co-volume. This critical point lies in $(0,b)^A$. At that vector every tetrahedral list drawn from these owners is genuine, whether or not the list belonged to $\mathcal S$.

**Proof.** The extended co-volume is convex and continuously differentiable, with gradient given by the extended angles on the nonnegative orthant and positive definite Hessian at every ordinary tetrahedron. These are the known local results of Luo–Yang, as recalled in Feng–Lin, Section 3.1 (L2)–(L4). They apply separately to every summand, without requiring that the collection $\mathcal S$ form a topological manifold.

The function $E_{\mathcal S,t}$ is continuous on the compact box $[0,b]^A$, so a minimum exists there. If a coordinate $L_e$ is at its lower face, all $m_e$ incident angles are zero (Lemma 7.2) and the derivative in the increasing coordinate direction equals $-t_e<0$. Thus a small feasible inward change lowers the energy. If $L_e=b$, each incident angle is at least $\theta$ and the derivative in the increasing coordinate direction is at least $m_e\theta-t_e>0$; again the inward change lowers the energy. This covers boundary corners too, by varying just the chosen coordinate. The minimum is therefore interior, and its gradient vanishes.

Every local restriction of this length vector has cosine coordinates in $(1,2)$ and is genuine. The Hessian of the summed co-volume at this point is positive definite: for any nonzero length variation, some owner has a nonzero variation and appears in a cell, so at least one local quadratic form is strictly positive and all others are nonnegative. A second positive critical point would be a second global minimum of the convex function. The function would then be constant along their segment, contradicting strict positivity of the Hessian near the genuine point. Hence the critical point is unique. Lemma 7.2 also proves genuineness of any six-slot list from the same owner lengths, including a list not used in the energy.

**Corollary 7.4 (Punctured-flat exclusion).** Let a finite tetrahedral face-pairing carrier have a positive generalized critical configuration with prescribed owner sums $\tau_e$. Let $\mathcal C$ be its set of flat tetrahedra. Remove every cell of $\mathcal C$, and write $m_e$ for remaining multiplicity and $f_e$ for the number of flat $\pi$ slots owned by $e$. If every $m_e\ge1$ and

$$
0<\tau_e-\pi f_e<m_e\theta\qquad\text{for every owner }e,
$$

then $\mathcal C$ is empty. In particular these sufficient conditions hold if every remaining multiplicity is at least five and every residual target belongs to $(0,\pi]$.

**Proof.** All removed angles are either zero or $\pi$, so the original shared-length vector is a positive critical point of the remaining-cell energy with residual targets $t_e=\tau_e-\pi f_e$. Theorem 7.3 places the unique critical point in $(0,b)^A$. But then every six-slot list from the same owners is genuine by that theorem, contradicting any removed flat cell. The particular condition follows from $5\theta>\pi$.

This test removes cells only from the analytic sum of co-volumes. It neither assumes a new topological triangulation of the puncture nor applies a global geometric existence theorem to the puncture.

**Theorem 7.5 (All two-high mixed cone targets on the actual carrier).** On the 160-tetrahedron, 25-owner actual carrier of Definition 2.2, let $H$ be any owner subset of size at most two. For every real target satisfying

$$
0<\tau_e\le\pi\quad(e\notin H),\qquad
\pi<\tau_e\le2\pi\quad(e\in H),
$$

there exists a unique positive shared-length generalized critical point, and every tetrahedron at that point is ordinary. It realizes the prescribed hyperideal cone metric. In particular all 300 two-owner supports, including the formerly residual 31 opposite pairs, have ordinary realization for their entire listed continuum of targets.

**Proof.** By Theorem 3.3 the positive generalized critical point exists. The empty and singleton cases and the 269 nonopposite two-owner cases are already ordinary. In each of the remaining 31 cases, Theorem 3.3 implies that any nonordinary positive critical point has exactly one flat tetrahedron. It has six distinct owner labels, and its two opposite wide slots belong precisely to the two high owners. Remove that cell. Each owner's remaining multiplicity is at least $d_e-1\ge5$. Subtract $\pi$ from each high owner's target; leave the other targets unchanged. The residual target vector is positive, with every coordinate at most $\pi$. Corollary 7.4 excludes the flat tetrahedron. Thus every positive generalized critical point for every two-high support is ordinary. The uniqueness argument of Theorem 3.3, applied now to every support, proves uniqueness of shared lengths.

This is a complete ordinary realization result for the specified mixed-target family on the actual carrier, not a nonsingular simultaneous full-turn realization for all 25 owners.

## 8. Sources and exact checking of the puncture argument

| Source | Use in this addition |
| --- | --- |
| [FourCycleEnvelopes.lean](https://github.com/the-omega-institute/trureturing/blob/306dd86e0b881625c52b583fc6afe581bdde4c8d/D5/S3/Geometry/Hyperideal/FourCycleEnvelopes.lean), blob 98c98db471e738b6e797ba7490d7c3d77b43336e | repo-derived local theorem cosine_mixed_comparison on the entire closed real cube, reused in Lemma 7.2. |
| [TwoLengthAngleSum.lean](https://github.com/the-omega-institute/trureturing/blob/306dd86e0b881625c52b583fc6afe581bdde4c8d/D5/S3/Geometry/Hyperideal/TwoLengthAngleSum.lean), blob f7f2c391886e3b93450e5d718c3a3edea9cdaf8d | repo-derived actual six-slot frame and rawNum/rawCos/extendedAngle. |
| [PositiveFlatClassification.lean](https://github.com/the-omega-institute/trureturing/blob/306dd86e0b881625c52b583fc6afe581bdde4c8d/D5/S3/Geometry/Hyperideal/PositiveFlatClassification.lean), blob 7440640cc8c7dd5dbc3d07fb03e4ed7389dcef2e | repo-derived positive_classification of genuine and unique closed flat sectors. |
| [IndependentEndpointBarrier.lean](https://github.com/the-omega-institute/trureturing/blob/306dd86e0b881625c52b583fc6afe581bdde4c8d/D5/S3/Geometry/Hyperideal/IndependentEndpointBarrier.lean), blob 7f5b72483cef26f07cde87e8d4855eb5b314f976 | repo-derived endpoint ratio $7/9$ as a barrier for full-turn degree-eight and degree-nine arguments. The present use of the endpoint for smaller residual targets is different. |
| Feng–Lin, [arXiv:2610.25217v1](https://arxiv.org/html/2610.25217v1), §3.1 (L2)–(L4), Lemma 3.2, Theorem 3.6; Luo–Yang, [arXiv:1404.5365](https://arxiv.org/abs/1404.5365), Proposition 4.10, Corollary 4.12, §4.1 after (4.2) | literature-attested: local extended co-volume convexity, differentiability, strict ordinary Hessian, positive original generalized solution. Theorem 7.3 uses the local analytic sum, not a global existence theorem on the reduced family. |
| Theorem 3.3 and Proposition 5.1 of this volume | repo-derived: exact topological cut classification and at-most-one-flat restriction before the new variational exclusion. |

The explicit small-box inverse, punctured-flat exclusion, and closing of the actual carrier's 31 residual classes are derived in the present addition. No world-priority assertion is made. This proof was independently mathematically reviewed.

As finite supporting checks, reconstructing the pinned actual occurrence lists and deleting each of the 160 cells in turn gives 4,000 remaining-owner count comparisons, minimum remaining multiplicity exactly five, and 480 opposite pair punctures across 31 distinct supports. In addition, the integer-scaled cosine formula on the grid $\{1,9/8,\ldots,2\}^6$ passes 531,441 exact numerator/radicand checks, including 59,049 upper-face comparisons $81N^2\le49RS$, 59,049 lower-face equalities $N^2=RS$, 262,144 strict-cube comparisons, the exact endpoint $N=21$, $R=S=27$, and the radical ordering $5\cdot81>19^2$. These arithmetic tests supplement the full cube comparison and variational proof; they do not establish the continuum result by sampling.

The remaining unrestricted full-turn ordinary target, targets with more than two high owners, and the full Lean encoding of the co-volume variational inverse are not settled by this addition.

## 追加锚（本行以下为增补区）

## 9. Ordinary realization of all critical triple-high supports

Theorem 7.5 settled every mixed target with at most two high owners. This addition raises the number of permitted high owners to three for the 210 supports containing at least two of the five degree-six owners of the actual carrier. The argument first uses the exposed-wide cut certificate and the uniform small-box inverse, then uses a rational anisotropic box to eliminate the last 30 cases. The proof derives exact inequalities on complete Cartesian boxes; it does not sample possible target angles.

**Definition 9.1 (Critical triple-high support).** In the carrier of Definition 2.2, put $D_6=\{0,6,9,20,23\}$. These are exactly the five owners of degree six. Every other owner has degree at least ten. A critical triple-high support is a set $H$ with $|H|=3$ and $|H\cap D_6|\ge2$. There are $\binom53+20\binom52=210$ such supports.

**Lemma 9.2 (Generalized feasibility and triple cut restriction).** On this actual carrier every set of owner targets with $0<\tau_e\le2\pi$ has a strict angle assignment. When exactly three owners are high, belonging to a critical triple-high support $H$, and all remaining targets are at most $\pi$, every positive generalized critical point has at most one flat tetrahedron. Every such flat tetrahedron must belong to the singleton cut catalog described below, with its opposite wide owners both in $H$.

**Proof.** Inspecting the actual 640 local corners using the face-color pairs of Definition 2.2 shows that no corner has three degree-six owner labels. Assign to every occurrence the corresponding target divided by its owner degree. Every positive corner sum is at most

$$
\frac{2\pi}{3}+\frac{\pi}{5}=\frac{13\pi}{15}<\pi,
$$

giving strict feasibility. Feng–Lin's positive generalized realization theorem (Theorem 3.6) therefore provides a positive critical point.

As in Lemma 3.1, every flat component is proper and each exposed high owner supplies at most one actual wide occurrence, covering its two incident faces. Thus every component has at most six boundary faces. There are at most $22+3\cdot2=28$ wide occurrences in the entire field because all targets are at most $2\pi$ and all low targets at most $\pi$. Consequently every flat component has at most fourteen tetrahedra.

Choose one occurrence of each of the three high owners, arbitrarily if that owner is not exposed, and delete their six paired-face indices from the dual graph. Every possible component is a union of connected deletion components with total size at most fourteen, connected in the original graph. Exhaustive exact enumeration, by the algorithm of Proposition 5.1 with three chosen occurrences and size bound fourteen, gives 336960 occurrence choices across all 210 supports. There are 141 distinct connected candidates counted per support, all singletons. Of these, 135 contain an opposite pair of high owners and the other six lack the necessary matching, so cannot be flat. There are 159 supports without any cut candidates.

Since every singleton flat tetrahedron exposes both of its wide occurrences, each of the corresponding two distinct high owners has at most one wide occurrence in the entire carrier. Two different singleton components would need four wide occurrences among only three high owners, contradicting this exposed-owner bound. Hence at most one tetrahedron is flat.

For any one candidate flat tetrahedron, puncture it as in Corollary 7.4, subtracting $\pi$ from its two wide-owner targets. The remaining multiplicity of every owner is at least five. All residual targets are in $(0,\pi]$ except the unused third high owner $u$, whose target remains in $(\pi,2\pi]$. If the remaining multiplicity of $u$ is at least ten, Corollary 7.4 excludes this candidate for every prescribed target. Together with the absent-cut supports, this settles the entirety of 180 of the 210 supports. The other 30 supports have 115 candidate puncture/unused-owner configurations with remaining degree five or six (the unused owner is necessarily in $D_6$). This is a proof step only; the following anisotropic inverse closes all those configurations as well.

## 10. Anisotropic inverse and final triple-high exclusion

**Lemma 10.1 (General nonflat rectangular box).** Suppose all six cosine coordinates of a tetrahedron are strictly greater than one, and for each opposite local pair $r,o$,

$$
(r-1)(o-1)<4.
$$

Then the tetrahedron is genuine.

**Proof.** In every selected-edge frame of Definition 7.1, all four adjacent coordinates are at least one. Thus

$$
N\ge2+2r-(r^2-1)o>-(r+1)^2,\qquad
R,S\ge(r+1)^2.
$$

The strict inequality follows by factoring the difference:
$2+2r-(r^2-1)o+(r+1)^2=(r+1)(4-(r-1)(o-1))>0$.
If $N\ge0$ the raw cosine is nonnegative, and if $N<0$ the denominator bound gives $N/(\sqrt R\sqrt S)>-1$. This excludes every flat sector of the positive-length classification and proves the claim.

**Definition 10.2 (Punctured anisotropic box).** For any of the remaining 115 candidate puncture/unused-owner configurations from Lemma 9.2, let $\sigma$ be the candidate tetrahedron, and $u\in D_6$ the unused third high owner. Give each actual owner the cosine cap

$$
B_e=\begin{cases}
9/2 & e=u,\\
2 & e\in D_6\setminus\{u\},\\
3/2 & e\notin D_6 .
\end{cases}
$$

Its length box is $\prod_e[0,\operatorname{arcosh}(B_e)]$. Every tetrahedron has six distinct owner labels, so at most one slot has cap $9/2$ and every other cap is at most two. Every opposite pair therefore has $(r-1)(o-1)\le7/2<4$ throughout the positive interior. Lemma 10.1 gives genuineness of every tetrahedron there, including the omitted $\sigma$.

**Lemma 10.3 (Certified anisotropic upper-face angle sums).** For each of the 115 configurations of Definition 10.2, with the cell $\sigma$ omitted, on the upper length face of any owner $e$ its sum of extended angles in the remaining cells is strictly greater than $\pi$ if $e\ne u$, and strictly greater than $2\pi$ if $e=u$.

**Proof.** Set the selected cosine coordinate $r=B_e$. For the upper bound on its cosine, decrease the opposite coordinate to one: the denominator is independent of this coordinate while its numerator decreases with it. The four adjacent coordinates vary independently in their closed cap intervals. In the actual carrier, after omitting the indicated cell and doing this reduction, exactly 50 ordered cap patterns occur. We give the fixed certificate data below; coordinates in the first column are multiplied by two, in order $(r,y,z,o,v,w)$. The bound on raw cosine is $k/1000$ and the ensuing strict radian angle floor is $h/100$.

| Scaled cap pattern | $k$ | $h$ |
| --- | ---: | ---: |
| 9,3,3,2,3,3 | 273 | 129 |
| 3,3,3,2,9,3 | 914 | 41 |
| 3,3,3,2,3,3 | 801 | 64 |
| 3,3,4,2,3,3 | 828 | 59 |
| 4,3,3,2,3,3 | 638 | 87 |
| 3,3,3,2,3,4 | 828 | 59 |
| 3,4,3,2,3,3 | 828 | 59 |
| 3,4,4,2,3,3 | 850 | 55 |
| 4,4,3,2,3,3 | 682 | 82 |
| 3,4,3,2,3,4 | 845 | 56 |
| 4,3,3,2,3,4 | 682 | 82 |
| 9,3,4,2,3,3 | 273 | 129 |
| 3,3,4,2,9,3 | 914 | 41 |
| 4,3,3,2,9,3 | 824 | 60 |
| 3,3,3,2,9,4 | 919 | 40 |
| 3,4,4,2,9,3 | 965 | 26 |
| 4,4,3,2,9,3 | 904 | 44 |
| 3,4,3,2,9,3 | 965 | 26 |
| 3,4,3,2,9,4 | 965 | 26 |
| 4,3,9,2,3,3 | 824 | 60 |
| 3,4,9,2,4,3 | 919 | 40 |
| 9,4,3,2,4,3 | 285 | 128 |
| 3,4,3,2,4,3 | 858 | 53 |
| 3,4,3,2,4,9 | 919 | 40 |
| 4,3,3,2,3,9 | 824 | 60 |
| 3,3,3,2,4,3 | 828 | 59 |
| 3,3,9,2,3,3 | 914 | 41 |
| 3,3,3,2,3,9 | 914 | 41 |
| 3,3,9,2,4,3 | 914 | 41 |
| 9,3,3,2,4,3 | 273 | 129 |
| 3,3,3,2,4,9 | 919 | 40 |
| 3,4,9,2,3,3 | 919 | 40 |
| 9,4,3,2,3,3 | 273 | 129 |
| 3,4,3,2,3,9 | 914 | 41 |
| 4,3,4,2,3,3 | 682 | 82 |
| 3,4,4,2,4,3 | 869 | 51 |
| 4,4,3,2,4,3 | 731 | 75 |
| 3,4,3,2,4,4 | 869 | 51 |
| 3,3,4,2,4,3 | 845 | 56 |
| 4,3,3,2,4,3 | 682 | 82 |
| 3,3,3,2,4,4 | 850 | 55 |
| 3,9,4,2,4,3 | 965 | 26 |
| 4,9,3,2,4,3 | 904 | 44 |
| 3,9,3,2,4,3 | 965 | 26 |
| 3,9,3,2,4,4 | 965 | 26 |
| 9,3,3,2,3,4 | 273 | 129 |
| 3,9,3,2,3,3 | 914 | 41 |
| 3,9,4,2,3,3 | 919 | 40 |
| 4,9,3,2,3,3 | 824 | 60 |
| 3,9,3,2,3,4 | 914 | 41 |

For precision, the verification of every row is as follows. Let $r',y',z',o',v',w'$ be coordinates multiplied by two, so $o'=2$. Use integer polynomials

$$
\begin{aligned}
\widehat N&=2(y'z'+v'w')+r'(y'v'+z'w')-2((r')^2-4),\\
\widehat R&=2r'y'w'+2((r')^2+(y')^2+(w')^2-4),\\
\widehat S&=2r'z'v'+2((r')^2+(z')^2+(v')^2-4).
\end{aligned}
$$

These are eight times the unscaled $N,R,S$ respectively, and thus preserve the raw cosine. Substitute each adjacent coordinate $x'=2+(C'-2)s_i$ with its integer cap $C'$ and $s_i\in[0,1]$, for $i=1,2,3,4$ in the order $y',z',v',w'$. The resulting polynomial

$$
p=k^2\widehat R\widehat S-10^6\widehat N^2
$$

has degree at most two separately in each of the four variables. If $p=\sum_i a_i s^i$ is its monomial expansion, its degree-two tensor Bernstein coefficients (each $i,j\in\{0,1,2\}^4$) are

$$
16b_j=\sum_{i\le j}a_i\prod_{d=1}^4
\frac{2\binom{j_d}{i_d}}{\binom{2}{i_d}}.
$$

Every right-hand side is an integer: the one-coordinate factor is $2$ for exponent zero, $j_d$ for exponent one, and $2$ for exponent two when $j_d=2$. The exact check of all 81 coefficients per row yields $16b_j\ge0$ in every case. Since the tensor Bernstein basis functions are nonnegative on $[0,1]^4$, this proves $p\ge0$ throughout each four-dimensional box, not merely at a finite collection of points. Radicands are positive. Hence the raw cosine is at most $k/1000$ (indeed its absolute value is bounded there after decreasing the opposite coordinate). Before decreasing the opposite coordinate it can only be smaller. Since $0<k/1000<1$, clipping also respects the upper bound.

Each row additionally satisfies the rational comparison

$$
1-\frac{x^2}{2}+\frac{x^4}{24}-\frac{x^6}{720}
>\frac{k}{1000},
\qquad x=h/100\in(0,1.6].
$$

The degree-six alternating Taylor lower bound on cosine applies on this interval. Therefore $\cos(x)>k/1000$ and the selected extended angle is strictly greater than $x$. The integer checks are exact, and all subsequent sums use these rational lower floors. Using the same literal local frame and owner lists as Definition 2.2, sum the table's $h$ over each remaining occurrence of an owner in each configuration. In all 2875 owner comparisons the following holds:

$$
7\sum h>\begin{cases}
4400 & e=u,\\
2200 & e\ne u.
\end{cases}
$$

The minimum positive integer slack is 108. Since $\pi<22/7$, dividing by 700 proves that the corresponding angle sums are greater than the required $2\pi$ or $\pi$. This is the stated global upper-face bound.

**Theorem 10.4 (Complete ordinary realization for critical triple-high supports).** For every one of the 210 critical triple-high owner sets of Definition 9.1, and all targets satisfying

$$
0<\tau_e\le\pi\quad(e\notin H),\qquad
\pi<\tau_e\le2\pi\quad(e\in H),
$$

there exists a unique positive shared-length critical point on the actual 160-tetrahedron carrier, and every tetrahedron at that point is genuine. Thus all 210 support classes realize ordinary hyperideal cone metrics for their entire indicated continuum of angle targets.

**Proof.** By Lemma 9.2 the original positive critical point exists and any flat component must be a singleton of the stated catalog. The ordinary cube inverse already excludes every possible flat candidate on 180 supports. It remains to consider the punctures with unused third high owner of remaining degree five or six, exactly the 115 configurations of Definition 10.2.

Remove the hypothesized flat tetrahedron and subtract $\pi$ from each of its two wide owners' targets. Every residual target is positive, and all except the unused third high owner $u$ are at most $\pi$, while its target is at most $2\pi$. On the compact anisotropic length box, minimize the sum of remaining-cell extended co-volumes minus the residual linear target function. A minimizer cannot lie on any lower coordinate face, as the corresponding angle sum is zero and target positive (Lemma 7.2's lower-face identity remains valid without the upper cap two). Nor can it lie on any upper face, by Lemma 10.3. Every minimizing vector is therefore interior. All cells with this vector are genuine, including the removed cell, by Lemma 10.1. The Hessian of the reduced energy is positive definite there, because every owner still occurs and each local ordinary Hessian is positive definite. Global convexity then forces uniqueness of its positive critical point, as in Theorem 7.3.

The original hypothetical degenerate critical vector also solves this same reduced target equation. It must equal the interior ordinary vector just constructed, which is impossible because the removed cell is genuine at that vector. Hence none of the remaining candidate flats is realized. Ordinary uniqueness for the original full cell family follows again from convexity and the positive Hessian at an ordinary point.

## 11. Exact certificate coverage and remaining boundary

The source geometry, local formula frames and co-volume results used here are the same pinned suppliers and external literature as Sections 5 and 8. All new finite checks are based on the actual owner partition, the original paired face graph and the exact rational polynomial formula; no independent geometric label assignment replaces the actual carrier. Lemma 10.1 uses only elementary inequalities and the existing positive flat-sector classification. Lemma 10.3 is a full-box polynomial positivity certificate using classical Bernstein basis identities. Theorem 10.4 is a new derived scoped result; no external publication priority is claimed.

The supporting replay has the following exact coverage: 210 supports, 336960 marked-occurrence choices, 640 corner-incidence tests, 141 singleton cut candidates (135 with the necessary opposite pairing); 180 supports settled by uniform inversion and 30 more by the anisotropic inversion. The latter stage checks all 115 candidate puncture/unused-owner configurations, 55200 opposite-cap comparisons, 2875 owner upper-face sums, 4050 integer-scaled Bernstein coefficients and 50 Taylor lower-angle comparisons. The rational table has a distinct entry for each actual upper-face cap pattern used. The positive minimum owner-sum slack is 108 in the displayed integer scale. Such finite checks establish the algebraic inequalities required by the proof; the continuum target quantifiers follow analytically.

The theorem remains restricted to critical triple-high supports, rather than all $\binom{25}{3}$ triples. It says nothing affirmative about the full-turn ordinary CFMP conjecture, the simultaneous full-turn target, or the general unrestricted high-support realization problem. No new assembled Lean certification is claimed.

Independent nonauthor audit verified the original enumeration and replay, and independently regenerated the connected cuts by a different union-find algorithm. For the anisotropic certificate, it reconstructed all 4,050 exact Bernstein coefficients by tensor interpolation at 0, 1/2 and 1, not by pointwise testing for positivity. The minimum scaled coefficient was 8,925,548,544; all 115 puncture configurations, 55,200 opposite-cap checks, 2,875 strict owner bounds (minimum scaled slack 108) and 50 exact Taylor comparisons were independently reproduced. The primary convexity and boundary argument was independently reviewed. These controls supplement the analytic proof rather than replace it.

## 追加锚（本行以下为增补区）

## 12. Arbitrary support with at most one critical high owner

This addition uses a direct anisotropic box on the original complete carrier, without hypothetical cell removal. Its range includes arbitrarily many high owners from the 20 owner classes of degree at least ten. Combined with Theorem 10.4, it finishes the case of every triple-high support.

**Definition 12.1 (One-critical target class).** Choose any critical owner $u\in D_6$ of Definition 9.1. Prescribe target sums $0<\tau_e\le2\pi$ on owner $u$ and every owner outside $D_6$, and $0<\tau_e\le\pi$ on the other four critical owners. It is not required that $u$ or the noncritical owners actually be high. Thus the union of these classes covers all high supports containing at most one critical owner.

Define the cosine cap $\widehat B_e$ by $\widehat B_u=9/2$ and $\widehat B_e=2$ for every other owner, with one exception: when $u=9$, give owner $4$ the cap $17/8$. This is a noncritical degree-ten owner. Every cell has six distinct owners. Each opposite cap product satisfies

$$
(\widehat B_e-1)(\widehat B_f-1)\le\frac72\cdot\frac98=\frac{63}{16}<4.
$$

Consequently every strictly positive shared-length vector in the resulting cap box has genuine tetrahedra, by Lemma 10.1.

**Lemma 12.2 (Upper faces of the one-critical box).** On the upper length face for any owner $e$ in the box of Definition 12.1, its sum of extended angles over all original cells is strictly greater than $2\pi$ for $e=u$ or $e\notin D_6$, and strictly greater than $\pi$ for $e\in D_6\setminus\{u\}$.

**Proof.** Apply the same exact four-adjacent-coordinate Bernstein and rational-angle certificate method as in Lemma 10.3. The full ordered cap patterns for the five boxes are now indexed by coordinates multiplied by eight, putting the opposite coordinate equal to eight for its lower endpoint. Here is the complete certificate data.

| Scaled cap pattern | Cosine bound numerator $k$ | Radian floor numerator $h$ |
| --- | ---: | ---: |
| 36,16,16,8,16,16 | 393 | 116 |
| 16,16,16,8,16,16 | 779 | 67 |
| 16,36,16,8,16,16 | 904 | 44 |
| 16,16,36,8,16,16 | 904 | 44 |
| 16,16,16,8,36,16 | 904 | 44 |
| 16,16,16,8,16,36 | 904 | 44 |
| 16,16,16,8,17,16 | 785 | 66 |
| 17,16,16,8,16,16 | 755 | 71 |
| 16,16,17,8,16,16 | 785 | 66 |
| 16,16,16,8,16,17 | 785 | 66 |
| 16,16,36,8,17,16 | 904 | 44 |
| 17,16,36,8,16,16 | 887 | 47 |
| 36,16,17,8,16,16 | 406 | 115 |
| 16,16,16,8,17,36 | 904 | 44 |

For scale $D=8$, the explicit integer cosine polynomials are

$$
\begin{aligned}
\widehat N&=D(y'z'+v'w')+r'(y'v'+z'w')-( (r')^2-D^2 )D,\\
\widehat R&=2r'y'w'+D((r')^2+(y')^2+(w')^2-D^2),\\
\widehat S&=2r'z'v'+D((r')^2+(z')^2+(v')^2-D^2).
\end{aligned}
$$

These are the original $N,R,S$ multiplied by $D^3$. In each row set $x'=D+(C'-D)s_i$ for the four adjacent coordinates independently, with $s_i\in[0,1]$. As in Lemma 10.3, the polynomial $k^2\widehat R\widehat S-10^6\widehat N^2$ has degree at most two per variable. Its 81 tensor Bernstein coefficients, multiplied by 16 and evaluated by the exact integer formula of that lemma, are all nonnegative. Hence the raw cosine, including before lowering the opposite coordinate, is at most $k/1000$ throughout the actual box. The same degree-six Taylor rational inequality at $h/100$ proves the selected extended angle strictly exceeds that radian floor. All 14 rows pass those exact tests.

For each of the five choices of $u$, sum the relevant integer floors over all original occurrences of every owner, not just some reduced cells. Set $B_e=4400$ for owner $u$ and every noncritical owner, and $B_e=2200$ for the other four critical owners. Direct evaluation of the actual owner lists yields

$$
7\sum h-B_e>0.
$$

The minimum over the 25 owners, separately for $u=0,6,9,20,23$, is respectively $290,290,234,290,290$. Dividing by 700 and using $\pi<22/7$ gives the claimed strict upper-face angle bounds.

**Theorem 12.3 (Ordinary realization for every one-critical target class).** Every target vector in Definition 12.1 has a unique positive shared-length critical point on the actual carrier. All tetrahedra at that point are ordinary, so the target is attained by ordinary hyperideal cone geometry.

**Proof.** Minimize the original extended co-volume energy on the compact length box of Definition 12.1. On a lower coordinate face every selected angle is zero by the formula in Lemma 7.2, which does not require an upper adjacent bound. The target is strictly positive, so the negative partial derivative prohibits a minimum there. On an upper coordinate face the strict bounds in Lemma 12.2 exceed the prescribed target, so the positive partial derivative prohibits a minimum there. The minimizer is interior and is an ordinary critical point by Lemma 10.1 and the strict opposite cap products. Every owner occurs, so the Hessian of the global energy is positive definite at this ordinary point. Convexity and the strict Hessian argument of Theorem 7.3 imply uniqueness of the positive critical point.

**Corollary 12.4 (All triple-high supports).** On the specified 160-tetrahedron carrier, for every high owner subset $H$ of size three and every target with $0<\tau_e\le\pi$ for $e\notin H$, $\pi<\tau_e\le2\pi$ for $e\in H$, there exists a unique ordinary positive shared-length realization. In particular all $\binom{25}{3}=2300$ triple-high supports are settled.

**Proof.** If $|H\cap D_6|\ge2$, apply Theorem 10.4 to one of its 210 support classes. Otherwise apply Theorem 12.3, choosing $u$ as the critical owner in $H$ if present, and any critical owner if absent. There are $\binom{20}{3}=1140$ triples with no critical owner and $5\binom{20}{2}=950$ with precisely one. These and the 210 critical triples partition the full 2300 support classes.

Theorem 12.3 also holds for all support cardinalities provided at most one of the five critical owners is high. In owner-subset counting this is $6\cdot2^{20}$ distinct supports (including the empty support), with the continuum of corresponding targets as stated. This is a count of covered support classes on this fixed carrier, not a count of separately solved general conjectures.

## 13. Exact certificate and remaining scope for the one-critical result

The actual source suppliers, incidence geometry, local cosine polynomial and Luo–Yang/Feng–Lin variational inputs remain those cited in Sections 5 and 8, and the full-box rational certificate mechanism is that proved in Section 10. No new external priority is asserted. The exact supporting computation for this addition checks 14 cap patterns, 1134 integer-scaled Bernstein coefficients, 14 rational Taylor lower-angle comparisons, 2400 actual opposite-cap products and 125 owner upper-face sums. The overall minimum positive integer slack in the comparison with the target bound is 234. These finite inequalities prove the required uniform analytic box barrier; they do not sample target realizations.

General high supports containing at least two critical owners and more than three highs are not classified by Corollary 12.4. The simultaneous full-turn ordinary problem and the unrestricted CFMP conjecture remain outside the asserted conclusions. The mathematical proof is ordinary source prose with exact certificates; it is not a new assembled Lean theorem.

Independent review reproduced all 14 cap patterns and 1,134 Bernstein coefficients using separate exact tensor interpolation, all positive with minimum scaled coefficient 50,470,160,695,296. Independently reconstructed endpoints gave exactly the 125 owner bounds and all 2,400 opposite-cap checks, minimum owner margin 234. This independently verifies the strictly inward cube boundary proof.

## 追加锚（本行以下为增补区）

## 14. An unequal small-coordinate box realizing every full-turn-bounded target

The previous additions classified positive target families by their high owner supports. The actual carrier already had a protected ordinary full-turn physical angle and face-transport theorem, as explained in Section 15; its strict-face proof also extends to all positive targets at most a full turn. This addition is not a first existence proof of those targets. Instead it gives a sharpened, quantified direct certificate on the complete carrier: a single box of unequal positive coordinate caps, all strictly less than two, with strict upper-face angle barriers above 6.512 radians at every owner. Unlike the puncture proofs, this certificate does not remove cells or reason about hypothetical flat components.

**Definition 14.1 (Exact owner-specific caps).** On the actual carrier of Definition 2.2, in its original owner order, use the cosine caps $B_e=b_e/10^6$, with the integer values in the following table. The columns $S_e$ and $M_e$ are the certified angle-floor sums and full-turn slack, respectively, from the next lemma.

| Owner $e$ | $b_e$ | $S_e$ | $M_e=7S_e-44000$ |
| ---: | ---: | ---: | ---: |
| 0 | 1903323 | 6595 | 2165 |
| 1 | 1001000 | 6512 | 1584 |
| 2 | 1001436 | 6532 | 1724 |
| 3 | 1238750 | 6594 | 2158 |
| 4 | 1257310 | 6590 | 2130 |
| 5 | 1238530 | 6594 | 2158 |
| 6 | 1994746 | 6595 | 2165 |
| 7 | 1001644 | 6562 | 1934 |
| 8 | 1120672 | 6591 | 2137 |
| 9 | 1896172 | 6594 | 2158 |
| 10 | 1119207 | 6591 | 2137 |
| 11 | 1205306 | 6592 | 2144 |
| 12 | 1005107 | 6560 | 1920 |
| 13 | 1184676 | 6592 | 2144 |
| 14 | 1004974 | 6572 | 2004 |
| 15 | 1014046 | 6570 | 1990 |
| 16 | 1062864 | 6588 | 2116 |
| 17 | 1075226 | 6586 | 2102 |
| 18 | 1006546 | 6549 | 1843 |
| 19 | 1059193 | 6585 | 2095 |
| 20 | 1934998 | 6594 | 2158 |
| 21 | 1005774 | 6559 | 1913 |
| 22 | 1249980 | 6591 | 2137 |
| 23 | 1906713 | 6594 | 2158 |
| 24 | 1004320 | 6556 | 1892 |

Every $b_e$ is strictly between $10^6$ and $2\cdot10^6$. The corresponding length box is $\prod_e[0,\operatorname{arcosh}(B_e)]$, which lies entirely within the closed cosine cube $[1,2]$; its positive interior is genuine by Lemma 7.2.

**Lemma 14.2 (Exact owner-wise full-turn angle barriers).** On the upper length face of owner $e$ in the box of Definition 14.1, its extended angle sum over all actual occurrences is strictly greater than $S_e/1000$ radians. Every $S_e$ is at least 6512, and every $M_e$ is positive, so each upper-face angle sum strictly exceeds $2\pi$.

**Proof.** At any selected occurrence of owner $e$, fix $r=B_e$ in the formula of Definition 7.1. All five other coordinates vary in intervals contained in $[1,2]$. By the original protected theorem cosine_mixed_comparison, the cosine is bounded above by the endpoint having the four adjacent coordinates at their respective owner caps and the opposite coordinate equal to one. This is a continuous inequality on the full Cartesian product, including its boundary. All such endpoint values are nonnegative by Lemma 7.2's numerator bound.

The verification of the exact endpoint angle floors uses only the actual owner lists, cap integers and arithmetic. Put $D=10^6$, and let $(r',y',z',D,v',w')$ be the scaled endpoint coordinates in the actual selected-edge frame. Use integer polynomials

$$
\begin{aligned}
N'&=D(y'z'+v'w')+r'(y'v'+z'w')-D((r')^2-D^2),\\
R'&=2r'y'w'+D((r')^2+(y')^2+(w')^2-D^2),\\
S'&=2r'z'v'+D((r')^2+(z')^2+(v')^2-D^2).
\end{aligned}
$$

They are $D^3$ times the original numerator and radicands. For an integer $h\in[1,1499]$, set $x=h/1000$ and write the degree-six Taylor lower bound on its cosine as $P(h)/Q$ with

$$
\begin{aligned}
Q&=720\cdot1000^6,\\
P(h)&=Q-360h^2\,1000^4+30h^4\,1000^2-h^6 .
\end{aligned}
$$

The exact checks at each of the 960 occurrences produce a positive integer $h$ such that

$$
N'>0,\quad R',S'>0,\quad P(h)>0,\quad
(N')^2Q^2<R'S'P(h)^2.
$$

Thus the endpoint cosine is strictly less than $P(h)/Q\le\cos(h/1000)$ by the alternating Taylor bound. The actual cosine before the endpoint comparison and after clipping is also strictly less than this rational cosine bound, and its dihedral angle is strictly greater than $h/1000$. This argument does not require a floating point angle or cosine evaluation.

The $h$ values can be reproduced deterministically by starting with integer interval $[0,1500]$, repeatedly testing its integer midpoint with the displayed exact strict inequality and positive $P(h)$, keeping a feasible lower endpoint and returning that endpoint when the interval width is one. Test its feasibility again. Summing these integers over each actual owner list gives the $S_e$ table above; the operation is independent for each occurrence even when several share the same endpoint word. There are 960 occurrence checks, 231 distinct endpoint patterns, and 12108 exact inequality evaluations including the binary searches and final checks. The returned floors range from 30 to 1223. The minimum $S_e$ is 6512, and the minimum slack $M_e$ is 1584. Since $\pi<22/7$, a positive $M_e$ proves $S_e/1000>2\pi$.

**Theorem 14.3 (Ordinary realization of every target in the explicit owner box).** On the actual 160-tetrahedron, 25-owner carrier of Definition 2.2, every prescribed target vector satisfying

$$
0<\tau_e\le\frac{S_e}{1000}\qquad(e=0,\ldots,24)
$$

has a unique positive shared-length critical configuration with every tetrahedron ordinary, realizing the prescribed hyperideal cone geometry. In particular the uniform target box $0<\tau_e\le 6.512$ radians is entirely ordinary-realizable on the carrier. The simultaneous ordinary full-turn target $\tau_e=2\pi$ for all 25 owners is realized.

**Proof.** The original extended co-volume energy is the finite sum of the local extended co-volumes, minus the target linear function. Minimize it over the compact length box of Definition 14.1. If any owner coordinate is zero, its entire extended angle sum is zero by Lemma 7.2's lower-face identity, and the increasing-direction derivative of the energy is $-\tau_e<0$. This prohibits a boundary minimum on that face. On any upper face, Lemma 14.2 gives angle sum strictly greater than $S_e/1000\ge\tau_e$, so its decreasing-direction derivative is negative; that face is also impossible at a minimum. Thus the minimum is interior and is an ordinary critical point by Lemma 7.2.

Every owner occurs, and each local ordinary co-volume Hessian is positive definite. As in Theorem 7.3, the global Hessian at the critical point is positive definite and the energy is convex throughout the positive orthant, so any second positive critical point would contradict strict convexity along their segment. This proves uniqueness of the shared positive lengths. All actual ordinary truncated faces glue by their common three edge lengths. At full-turn targets the circular links around all actual edges have total angle $2\pi$, so there is no interior cone-angle singularity. The actual compact hyperideal manifold carrier therefore admits an ordinary geometric triangulation with the prescribed positive lengths, including nonsingular geodesic-boundary hyperbolic geometry at the simultaneous full-turn target.

**Corollary 14.4 (Every high support on the fixed carrier).** For any owner subset $H\subseteq\{0,\ldots,24\}$, every vector with $0<\tau_e\le\pi$ for $e\notin H$ and $\pi<\tau_e\le2\pi$ for $e\in H$ admits a unique ordinary realization on the actual carrier.

**Proof.** All 25 target bounds belong to the explicit uniform box of Theorem 14.3. None of the earlier restrictions on the number or incidence of high owners is needed. There are $2^{25}$ support classes in this fixed carrier, counted combinatorially rather than as different mathematical conjectures.

## 15. Provenance and precise novelty boundary of the full-turn certificate

The exact actual carrier is the same pinned CFMPConnectedMixedCapObstruction source of Definition 2.2, Git blob 131f1d035e49f42c714f49a240193784d2c10c29. Its original mixed-cap score scheme uses cap three for degree-six owners, with finite mixed-cap tests and uniform-cap obstruction results; the new certificate is a distinct unequal cap vector lying entirely in the protected comparison cube. The existing protected FourCycleEnvelopes.cosine_mixed_comparison (blob 98c98db471e738b6e797ba7490d7c3d77b43336e) supplies the continuous endpoint inequality for the original six-coordinate formula, while PositiveFlatClassification.positive_classification (blob 7440640cc8c7dd5dbc3d07fb03e4ed7389dcef2e) supplies the underlying genuine/flat dichotomy. Classical extended co-volume facts of Luo–Yang and Feng–Lin are used exactly as in Sections 2, 7 and 8.

**Prior protected result and exact distinction.** The prior main-repository [CFMPPhysicalCarrierTransport.lean](https://github.com/the-omega-institute/trureturing/blob/dev/D5/S3/Geometry/Hyperideal/PhysicalCap/CFMPPhysicalCarrierTransport.lean), blob 5ebfdae7bc742879c10938c0b4d4f59be1517fa7b, theorem physical_corrected_zero_with_face_transport, already proves an ordinary full-turn physical angle configuration on the same literal 160-cell carrier: $1+1/16384<x_e<\operatorname{capR}(e)$, true owner sums $2\pi$, every physical angle in $(0,\pi)$, and exact paired-face cut and radial cosh-metric transport. It explicitly does not construct the topological quotient. Its private proofs Total_upper, Total_lower, sector_strict and actual_physical_mixed_cap_zero_curvature use strict-face Brouwer in the corrected physical formula. Substituting an arbitrary target $\tau_e$ with $0<\tau_e\le2\pi$ into $2\pi-\operatorname{Total}$ preserves their strict-face signs, so that earlier method also gives ordinary configurations for the entire full-turn-bounded positive target family. This overlap is explicit: the earlier mixed-support existence and full-turn existence conclusions in this volume are not claims to first resolution of an open carrier problem. The exposed-wide cut classifications, punctured inverse and exact target-box estimates remain distinct results and alternative proofs.

The old cap vector uses cap three on the five degree-six owners, cap $34/20=1.7$ on owner 4, and cap $29/20=1.45$ on the other nineteen noncritical owners. Its physical winding supplier, [CFMPPhysicalWinding.lean](https://github.com/the-omega-institute/trureturing/blob/dev/D5/S3/Geometry/Hyperideal/PhysicalCap/CFMPPhysicalWinding.lean), blob 1203fdace2e2a9cfcfd08393e627671fa0d113e4, theorem physical_owner_full_turn, proves a strict full-turn upper-face bound via prefixes. For example, owner 3's ten equal prefix rational directions are $3271/10000$, giving the bound $20\arctan(3271/10000)$. This certified floor is strictly less than 6.512 by the rational inequality $\arctan z\le z-z^3/3+z^5/5$ for $z=3271/10000\in(0,1)$. Thus the new guaranteed uniform 6.512-radian box improves even the smallest explicit prior prefix-floor guarantee. This is a comparison of proved lower barriers, not an upper bound on the true attainable angles of the old box. The new certificate uses all actual occurrences and lies strictly below cosine two (maximum cap $1.994746$ instead of three), with owner 3's new cap $1.238750$ and certified floor $6.594$. It also supplies the variational uniqueness argument of Theorem 14.3 with an explicit coordinatewise target range. The old theorem's lower separation bounds and exact metric transport remain valid contributions and are not replaced or weakened.

The new result is an independently checkable sharpened coordinate and ordinary target-box certificate on the specific actual carrier, not the first ordinary full-turn existence theorem there and not a proof of the general CFMP conjecture, which has a known counterexample in the cited Feng–Lin paper. All earlier narrower support theorems remain in the volume as historical alternative arguments with the priority qualification given here. No new assembled Lean certification is claimed.

Independent nonauthor audit rebuilt the literal incidences and exact endpoint frames and reproduced all 960 slots, 231 cap patterns, 25 owner sums, and the minimum 6512 milli-radian strict floor; the unchanged replay also verifies 12,108 integer inequalities. The prior #41215 exact common vector and #41785 written conditional fixed-carrier atlas are explicitly credited. The contribution here is the substantially smaller certified cap and the larger quantitative ordinary target box, not first full-turn existence or first assembled atlas. The current exact original source blob of `CFMPPhysicalCarrierTransport.lean` is `5ebfdae7bc742879c10938c0b4d4f59be1517fa7b`.

## 追加锚（本行以下为增补区）
