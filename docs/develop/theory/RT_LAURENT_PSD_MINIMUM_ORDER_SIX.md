# Six-vertex rational PSD-completion obstruction on K_{2,2,2} (min-fill two)

## Statement / relation to prior work

There exists an integer partial symmetric 6×6 matrix whose specified graph is exactly K_{2,2,2} (all diagonals specified, precisely three disjoint missing offdiagonals), with exactly one real PSD completion, of rank4, and each missing entry irrational. This sharpens our previous independently audited Laurent 2000 counterexample #1972 from nine vertices to six and provides an actual obstruction to the remaining generic three-alias PSD-completion step in CP6 Case13. It is the same Laurent public-problem family, not a new KPI. It does **not** claim a rational completely positive factorization counterexample, nor that this matrix itself is a Case13 twisted CP Gram.

Literature: Laurent, *Polynomial instances of the positive semidefinite and Euclidean distance matrix completion problems*, SIMAX 22(3) (2000), §1.3 p877, DOI 10.1137/S0895479899352689, [primary PDF](https://ir.cwi.nl/pub/2111/2111D.pdf), asks the general rational completion question and §4 Lemma4.2 establishes the rational completion property for minimum fill-in at most1. K_{2,2,2} has min-fill2: deleting any one of its three missing pairs from the set of missing pairs leaves two missing disjoint pairs, whose four endpoints form an induced 4-cycle; adding two missing edges leaves a complete graph minus one edge, which is chordal. Thus the sufficient condition min-fill≤1 cannot be improved to min-fill≤2. The general polynomial decision theorem for fixed fill-in is not contradicted: a real semialgebraic witness is not necessarily rational. Targeted search for rational PSD completion K2,2,2/min-fill2/six-vertex counterexample returned only Laurent's general decision theorem and unrelated rank/Gram dimension literature. The graph K2,2,2 already plays a role as the Gram-dimension obstruction in Laurent–Varvitsiotis 2012, arXiv:1204.0734; that is a rank-bound result, not rational feasibility. No absolute priority guarantee; independent review requested.

## 1. Literal input and exact full completion

Order vertices 1,...,6, missing pairs (1,2),(3,4),(5,6).
```
1744   ?    160 -140 -1092 120
 ?     76    68  -13  -120  51
160    68   224   ?    232 106
-140  -13    ?    32   200   8
-1092 -120  232  200  1312   ?
120    51   106    8    ?   64
```
Let t=√5, J=diag(X,X,X) where X=[[0,1],[1,0]]. Let B0 be the displayed matrix filling the missing positions by the integers 53,−165,−167 respectively. The exact unique completion will be G=B0+93t J. Thus the three missing values are 53+93√5, −165+93√5, −167+93√5. All are irrational; no constraint correlating the three missing entries is imposed.

Use the following two-column matrices V∈Q(t)^{6×2}, V' its algebraic conjugate t↦−t, and rational L∈Z^{6×2}:
```
V =
[ 0          1    ]
[ 5−t        0    ]
[ t         −1−t  ]
[−10−2t     −2t   ]
[ t          2    ]
[−10+2t      5−t  ]
L =
[ 10    2 ]
[−34  −14 ]
[ −1    1 ]
[ −4   −2 ]
[  6    0 ]
[  0    6 ]
```
Direct arithmetic t²=5 gives
B0 V=−93t J V,
B0 V'=93t J V',
B0 L=−279 J L;
Vᵀ J V'=0, Vᵀ J L=V'ᵀ J L=0,
Vᵀ J V=[[-40t,−10+20t], [−10+20t,40]],
V'ᵀ J V'=[[40t,−10−20t],[−10−20t,40]],
Lᵀ J L=[[-672,−174], [−174,−60]].
The determinants of these 2×2 blocks are respectively −1200t−2100<0, 1200t−2100>0, and 10044>0. The second is positive since t>7/4 (indeed t²=5>49/16). The third block is negative definite (diagonal −672<0 and determinant>0); the second positive definite. The first is invertible, and the offdiagonal blocks vanish. Therefore the 6×6 matrix P=[V,V',L] has invertible Pᵀ J P, hence P invertible. Congruence gives
Pᵀ G P = diag(0_{2×2}, 186t V'ᵀ J V', 93(t−3)Lᵀ J L).
All nonzero blocks are positive definite because 0<t<3 and LᵀJL negative definite. Hence G is PSD rank4 with kernel exactly span V. This is a constructive exact PSD certificate; no floating eigenvalues used.

## 2. Universal uniqueness over all ranks from zero-masked rank-two stress

Let H=diag(1,t)>0, W=V H Vᵀ, PSD rank2. Direct multiplication shows W_{1,2}=W_{3,4}=W_{5,6}=0. Every row of V is nonzero. Since G V=0, ⟨W,G⟩=0. For any real PSD completion X of the literal input, W has zero entries at precisely the potentially varied positions, so ⟨W,X⟩=⟨W,G⟩=0. As X≥0 and H>0, the sum of the two nonnegative quadratic forms in the two V columns has zero trace, implying X V=0. Let X−G have arbitrary real differences δ1,δ2,δ3 at the three missing pairs, respectively; then X−G=diag(δ1 X_exchange,δ2 X_exchange,δ3 X_exchange). Its product by V is zero. Each missing-pair row block contains nonzero rows, so each δ_i=0. This proves unique real PSD completion, not merely one unique minimum-rank completion. Irrational missing values rule out rational completion.

This rank2 stress is an initial facial reduction certificate reaching the minimal face in one step (rank6−rankG=2), unlike earlier 9-vertex witness of singularity degree2. It is intrinsically irrational: any real symmetric rational PSD reducing certificate Y has YG=0 and by conjugation Y G'=0 for G'=B0−93tJ; subtract to obtain Y(186tJ)=0, hence Y=0. In fact this rational obstruction holds at every purported first step even without graph support. Thus no nontrivial rational facial reduction can start.

## 3. Relevance and hard boundary for actual CP6 Case13 all-three aliases

The all-three real-multiplier (Θ=π) tied alias sector of the genuine Afonin–Hildebrand–Dickinson Case13 has three disjoint missing entries in the twisted matrix M(−1). The previous rational factorization theorem for ≤2 aliases relies on Laurent min-fill1. Our explicit K2,2,2 witness shows that the direct generic graph-rationality extension for all three missing pairs is false, even for a unique rank-four PSD completion with real and imaginary phase-kernel vectors having pairwise orthogonality: take complex w_i=V_{i1}+i√t V_{i2}; W_{ij}=Re(w_i conjugate(w_j)); opposite pairs are nonzero orthogonal. Thus the pure-imaginary ratio condition used in the Case13 uniqueness argument does not by itself recover rationality.

However actual Case13 M(−1) also arises from twisted nonnegative local zero factors supported on three- or four-consecutive-row arcs; its nonopposite signs are forced by seam and the alternating factor (−1)^i in the actual phase vector. For genuinely all-tied positive phases, every nonopposite entry with positive magnitude satisfies sign(M_ij Re(w_i conjugate(w_j))) = (−1)^δ where δ∈{1,2} is shortest cyclic row displacement. Hence among the twelve nonopposite positions the negative products must form precisely a six-cycle (degree two at every vertex). This sign is invariant under row sign gauges and positive scales. Our constructed G,W violates that pattern: vertex 5 (1-based) has negative products with all four nonopposite vertices 1,2,3,4, while vertex4 has only one negative. So this exact literal Gram is **not** a valid Case13 twisted Gram, and its irrational PSD completion cannot be promoted to a rational CP6 nonfactorization counterexample. The additional positive local-factor and rational physical A conditions remain the open residual. A preliminary numerical LP for this V in the physically sorted phase order (1-based 2,4,5,1,3,6) also found no strictly positive cycle coefficient T whose ordinary A=V(1) T V(1)ᵀ was rational; this numerical failure is not a theorem and is not used for the PSD result. No general Case13 closure asserted.

## 4. Exact replay

The companion pure-Python/SymPy script constructs the literal integer B0, V,V',L,J, verifies 36 eigen-action scalar equations, all Gram restrictions and determinants, 36 PSD congruence identities, exact masked W support and trace, and distinct missing irrational values. It additionally checks the nonopposite sign-pattern obstruction by exact algebraic sign. Run with Python and SymPy; no random/numerical dependence.  This is the Laurent same-family companion only; independent priority/proof review requested.


# Independent PASS — K_{2,2,2} six-vertex Laurent sharpening

Audited the full proof the accompanying dossier and executed untouched the accompanying dossier, Python/SymPy EXIT0, output:
PASS integer order 6/rank4 PSD congruence; three irrational entries; masked rank2 stress; exact Case13 sign-degree obstruction [2, 2, 3, 1, 4, 2]

Primary Laurent 2000, SIAM J Matrix Anal Appl 22(3), DOI 10.1137/S0895479899352689, https://ir.cwi.nl/pub/2111/2111D.pdf §1.3 p877 lines192–206 explicitly asks rational completion whenever a real PSD completion exists. Lemma4.2 pp886–887 lines593–607 proves rational completion for min-fill1; Thm3.1 covers chordal. The new integer partial matrix has no unspecified diagonals and exactly the three missing disjoint pairs. Any one added edge leaves two missing disjoint pairs, on whose four endpoints the induced subgraph is exactly C4. Adding two leaves one absent edge in K6, which is chordal (on any four vertices an induced cycle would need two distinct missing chords; any longer induced cycle also needs more than one absent edge). Thus min-fill exactly2, demonstrating sharpness of the min-fill≤1 uniform rationality guarantee. No contradiction to Laurent's fixed-min-fill polynomial decision theorem.

## PSD and uniqueness
All specified entries match B0, and the three unknowns alone are changed by 93√5 times J, the block-diagonal exchange matrix; J invertible. Exact replay independently establishes all eigen-actions and Gram identities, using algebraic simplification only. For t=√5, V and conjugate V' have the two J-Gram determinants −1200t−2100<0 and 1200t−2100>0, respectively. L block determinant 10044>0, with negative diagonal entry −672. These and zero off-blocks prove P=[V,V',L] invertible, since PᵀJP invertible. The G congruence has two strictly positive definite blocks: 186t V'ᵀJV', and 93(t−3)LᵀJL (negative scalar times negative definite), plus one zero two-block. Thus PSD rank4, with exact kernel span(V). All inequalities follow from t²=5 and t>0, including 7/4<t<3. No rank assumption on arbitrary completions.

Take W=V diag(1,t) Vᵀ≥0, rank2. Every missing-pair entry is zero: in the first pair the two rows have disjoint coordinates; rows3 and4 give t(−10−2t)+t(−1−t)(−2t)=0; rows5 and6 give t(−10+2t)+2t(5−t)=0. Thus every completion X has trace(WX)=trace(WG)=0 since supported entries agree. For X PSD and t>0, each quadratic form along V's two columns is nonnegative, so both vanish individually, implying XV=0. Hence (X−G)V=0. The only possible variations are the three real scalars at disjoint pair blocks. Each block is scalar times the invertible 2×2 exchange, and the corresponding V row block is not zero. Each scalar must be zero. Therefore G is the unique PSD completion overall. Irrational missing values 53+93t, −165+93t, −167+93t prove rational impossibility.

The stress reduces directly to the minimal PSD face with support range(G), since rankW2 and rankG4, so singularity degree1 (strict feasibility fails, one nonzero exposing step suffices). No nonzero rational PSD stress orthogonal to G exists: if rational Y≥0 and trace(YG)=0, then YG=0; conjugate in Q(t) to Y(B0−93tJ)=0, subtract and invert 186tJ. Thus any rational exposing matrix must vanish, even before imposing its three masked positions.

## Scope and priority
This is a strong sharpening of already audited and delivered Laurent #1972, same public problem, not another KPI. Exact K_{2,2,2} min-fill2 and order6 improve the original order9 obstruction; no claim of globally smallest order. The phase-type stress's masked orthogonal opposite pair structure alone does not imply rational completion. But this witness does NOT satisfy the actual all-tied CP6 Case13 physical phase/local-factor restrictions. The exact sign pattern has negative-product degrees [2,2,3,1,4,2], not the necessary six-cycle pattern of degree2 throughout; row signs or positive scales do not alter the product signs. No CP6 counterexample, no general Case13 theorem, and no numerical LP evidence relied upon. Bounded targeted priority search found known Laurent result but no earlier rational K_{2,2,2} completion obstruction; Laurent–Varvitsiotis Gram dimension distinction is rank-bound, not rational feasibility.


# Minimum-order theorem for rational PSD matrix completion (order six sharp)

## Scope and theorem

Every finite rational symmetric partial matrix of order at most five that admits a real PSD completion admits a rational PSD completion, even when only a subset of diagonal positions is prescribed. Combined with our literal integer K_{2,2,2} order-six unique irrational witness in `dec31-laurent-psd-six-k222-counterexample.md`, this proves six is the exact minimum possible order for a Laurent 2000 rational-PSD-completion counterexample. This is the same public open-problem family, not a second KPI. Additionally every cycle graph, of arbitrary length, has the rational completion property.

Primary supplier: Laurent, *Polynomial instances of the positive semidefinite and Euclidean distance matrix completion problems*, SIMAX 22(3), 874–894 (2000), DOI 10.1137/S0895479899352689, §4 Lemma 4.2 [PDF](https://ir.cwi.nl/pub/2111/2111D.pdf): rational partial matrices with all diagonals specified and graph of minimum fill-in ≤1 have rational PSD completions whenever feasible. We use this established theorem. We also use Laurent, *Cuts, matrix completions and graph rigidity*, Math. Prog. 79 (1997), 255–283, [PDF](https://pure.uvt.nl/ws/portalfiles/portal/1215894/Matrix.pdf), §3 Eq.(1) printed p.260 and §4.1 Theorem6 p.265, giving elliptope projection via metric-cycle inequalities for graphs without K4 minors. The latter is credited, not re-proved.

## 1. Reduction of unspecified and zero diagonals

Start with any real PSD completion X. For each originally unspecified diagonal choose a rational integer m_i≥X_ii and add m_i−X_ii in that diagonal position, zero elsewhere. This adds a PSD diagonal matrix, preserving all originally specified entries. Assign the chosen integer values to those diagonal positions. The result is an all-diagonals-specified rational partial problem, still feasible. Any rational completion of the augmented problem completes the original. Thus no restriction on which diagonal entries were originally specified remains.

Every prescribed diagonal is nonnegative by feasibility. If a prescribed diagonal is zero, every entry in that row/column in a PSD completion is zero (2×2 principal minors). Every prescribed incident offdiagonal entry is consequently already zero. Remove this vertex, solve the smaller partial problem, and reinsert an identically zero row/column. Equivalently for the cycle theorem, after removing any zero vertex the graph is a disjoint union of paths and hence chordal. We may therefore assume all diagonals strictly positive on the cases remaining below.

## 2. Graph classification for order at most five

If G is chordal, min-fill=0; if order ≤3, every graph chordal. For order4, any nonchordal graph is exactly C4 (an induced 4-cycle uses all vertices), so one added chord suffices.

For order5, if G is nonchordal it has an induced 4- or 5-cycle. If induced C5 exists, all vertices lie on it and G is exactly C5. Otherwise choose an induced C4 on four vertices. Its complement H on those four vertices consists of precisely two disjoint edges e,f. Let v be the fifth vertex. If v has a neighbor, retain one of e,f containing such a neighbor; otherwise retain either. Delete the other edge from H, forming H'. Among the four original vertices H' has only the retained edge. If an induced 2K2 existed in H', it would have to involve v, with the retained edge as one of the two edges, and v joined to an endpoint outside the retained edge while not adjacent to either retained endpoint. But this contradicts the choice of retained edge (or v has no neighbors). Thus no induced 2K2. An induced C5 in H' would use all five vertices and upon deleting v leave a 4-vertex path with three edges, whereas only one edge remains among the four; impossible. The complement G' of H' therefore has neither induced C4 (complement 2K2) nor induced C5 (self-complementary). With only five vertices it is chordal. G' differs from G by one added edge. Thus every graph of order≤5 other than exactly C5 has min-fill≤1 and Laurent's Lemma4.2 applies.

Independent finite enumeration supplements this analytic proof: all 1024 labeled 5-vertex graphs, precisely 12 labeled C5 have min-fill>1; all have min-fill2; one isomorphism class. For n≤4 no exceptions.

## 3. All cycle graphs have rational PSD completion property

Let C_n have positive rational specified norms squared d_i, rational consecutive inner products g_i=g_{i,i+1}, indices modulo n, and assume feasible. Base n=3 is already completely specified, and n≤2 trivial. For n≥4 normalize by positive diagonal congruence: c_i=g_i/√(d_i d_{i+1})∈[-1,1], and define θ_i=arccos c_i. Normalization need not preserve rationality; we return to original g_i,d_i to prove the result.

### 3.1 Collinear edges and strict interior

If |c_i|=1, Gram vectors satisfy v_{i+1}=k v_i with k=g_i/d_i a nonzero rational. Remove vertex i+1; its other edge to i+2 determines the replacement edge inner product g_{i+1,i+2}/k with vertex i. This is rational and compatible by original feasibility. The remaining graph is a shorter cycle (or triangle); by induction it has rational PSD completion. Reinsert a rationally proportional row/column with norm squared k²d_i=d_{i+1}. This handles both θ=0 and θ=π, repeated until no collinear edge remains.

Now all θ_i lie in (0,π). Laurent 1997 Theorem6 applied to a cycle (no K4-minor) says its normalized edge data is feasible iff θ satisfies
Σ_{i∈F}θ_i−Σ_{i∉F}θ_i ≤ (|F|−1)π for every odd subset F of cycle edges,
with bounds 0≤θ_i≤π. If all inequalities strict, continuity of arccos on (−1,1) yields an open neighborhood of c in the feasible normalized edge-set. For λ∈(0,1) sufficiently close to1, c/λ lies in this neighborhood, so there is a correlation matrix Y completing c/λ. Then λY+(1−λ)I is positive definite and has prescribed normalized data c. Undo the positive diagonal congruence: this yields a real positive definite completion of original rational d_i,g_i. Positive definiteness is open in the full matrix space, so approximate all free entries by rationals sufficiently closely, leaving specified rational entries unchanged. Thus a rational positive definite completion exists.

### 3.2 Boundary and switching to one long edge

Otherwise some odd F has equality. Choose one edge e∈F. The set F\{e} has even cardinality; on a cycle every even set of edges is the cut of a vertex subset, by assigning signs successively around the cycle. Multiply each vertex vector by that sign. This changes signs of incident prescribed g_i, preserves rational data, and replaces θ_i by π−θ_i precisely on F\{e}. Use the switched angles/data from now on. The equality becomes exactly θ_e=Σ_{i≠e}θ_i, where every angle is strictly between0 andπ. Thus cut the cycle just at e, traverse the remaining oriented path, place the first vector at polar angle0, the next at cumulative positive angle, etc. The last vector is at angle θ_e<π. Norm √d_i. The closing edge e has directed angle −θ_e; the other edges have directed angles +θ_i. This is a real rank-two realization with exactly the specified g_i. It remains to show its full Gram rational; sign-switching back then preserves rationality.

### 3.3 Galois radical lock, avoiding normalization denominators

Set r_i=√(d_i d_{i+1}−g_i²)>0; these are positive square roots of positive rationals. Set ε_i=+1 for all short path edges, ε_e=−1 (cyclic direction follows path and closes over e). Then g_i+i ε_i r_i = √(d_i d_{i+1}) exp(i ε_i θ_i). The telescoping product is
Π_i (g_i+i ε_i r_i) = Π_i d_i,
because sum signed angles is zero and every d_i>0. This is an identity in K(i), where K=Q(r_1,...,r_n) is a finite real multiquadratic Galois extension of Q (some radicals can already be rational). Every automorphism σ of K/Q extends to K(i) fixing i, since K is real and i∉K. Each σ(r_i)=±r_i. Apply σ to the product identity, divide by the original (every factor nonzero), and obtain
exp(−2i Σ_{i flipped} ε_i θ_i)=1.
Consequently the signed subset angle sum belongs to πZ. Since θ_e=Σ_{i≠e}θ_i<π and every summand is positive, every nonempty proper subset has a strictly positive signed sum in (0,π) if it omits e; if it contains e but omits another edge its signed sum is strictly negative in (−π,0). Therefore no nonempty proper subset can flip, and for every σ either all radicals flip or none. Hence every ratio r_i/r_j is Gal(K/Q)-invariant and belongs to Q. In particular r_i r_j∈Q, and the product of any even number of edge radicals is rational. This remains valid if K=Q (then all radicals rational). No assumption of algebraic independence is used.

For any two vertices u,v on the cut path, traversing the unique segment from u to v gives the completed dot product
G_{uv}= Re Π_{i∈segment}(g_i+i r_i) / Π_{interior vertices j} d_j.
The denominator is rational and nonzero (empty interior product1). This follows by multiplying the √(d_i d_{i+1}) factors along the segment, leaving √(d_u d_v) only after division by the internal norm-squares. Every term contributing to the real part contains an even number of factors i r_i, and all g_i are rational. Therefore every Gram entry is rational. This proves the boundary case and completes the induction for every cycle length.

For C5, §3 covers the sole graph missing from §2, proving order≤5 rational completion. Combined with the explicit 6×6 witness, exact order minimum six, even when some diagonals originally unspecified and even with arbitrary positive diagonal data.

## 4. Prior art, boundaries, evidence

The rational cycle proof is a new independently derived synthesis of Laurent's cycle feasibility theorem and a Galois lock under a tight cycle inequality. Prior targeted searches for exact rational PSD completion cycle/rational cycle/radical/angle/multiquadratic return Laurent's general feasibility and Gram-dimension results; no same order-six sharp theorem yet found. This does not assert that rational completability holds for all K4-minor-free graphs or all min-fill2 graphs, nor that every real PSD completion is rational. The cycle theorem may be independently known; no duplicate priority KPI. Same Laurent rational-completion problem; independently audit prior art before any global claim.

Exact replay `dec31-laurent-psd-minimum-order-six-replay.js` independently enumerates all graphs up to five, validates unique C5 exceptional class and min-fill two, and checks rational path/cycle complex-factor identities with nonsquare positive rational diagonals and common radical factors, including complete sign-subset replay. The mathematical proof above establishes the general statements without reliance on these controls.


# Independent PASS — exact minimum order six and arbitrary cycle rational PSD completion

Audited the accompanying dossier and executed untouched JS replay EXIT success: PASS graphs 1099, cycle edge factors 252, flip subsets 6096, full Gram dots 714. Independently enumerated graphs using simplicial elimination rather than cycle detection; exception counts n=1,2,3,4,5: 0,0,0,0,12. Five-vertex masks in lex edge order [220,234,316,358,425,453,570,598,665,707,789,803] all literal C5.

## Analytic graph and diagonal reduction
Adding nonnegative diagonal mass at originally unspecified positions can rationally enlarge each without disturbing any originally fixed offdiagonal, preserving PSD. Apply all-diagonal theorem to augmented instance; rational completion still solves original. A fixed zero diagonal implies entire row zero by 2×2 PSD, so remove and reinsert. Independent simple graph proof: nonchordal graph n≤5 has induced C5 (whole graph exactly C5) or induced C4. In latter add one C4 diagonal. If optional fifth vertex has all four neighbors, it is universal and can create no new induced ≥4-cycle, so either diagonal works. Otherwise its C4-neighborhood contains at most one nonadjacent pair; choose that diagonal (arbitrary if none), making fifth vertex simplicial and filled C4 chordal. Thus only C5 min-fill>1. Primary Laurent 2000 Lemma4.2 provides the others. C5 min-fill exactly2 by single chord leaves induced C4 and two chords from one vertex triangulate.

## Arbitrary cycle proof and Galois lock
Primary Laurent 1997, Cuts, matrix completions and graph rigidity, https://pure.uvt.nl/ws/portalfiles/portal/1215894/Matrix.pdf p265 Theorem6 (PDF index10 lines369–372) gives normalized elliptope via cos(pi*metric polytope) iff no K4 minor; formula Eq1 standard odd-set cycle inequalities. It is used only for actual cycle with positive diagonal normalization, not assuming normalization rational.

If singular adjacent 2×2 Gram edge, vectors are proportional by rational k=g_i/d_i≠0; remove redundant vertex and replace edge with rational old inner product divided by k. Reinsert via proportional row, PSD and rationality preserved. If strict all cycle inequalities and normalized data inside (-1,1), feasible normalized region contains open neighborhood by continuity. Choose λ<1 close enough that c/λ feasible; convex mix λY+(1−λ)I is PD original completion after unnormalizing, then rationally approximate free entries in open PD neighborhood.

If an odd subset F cycle inequality takes equality, choose e∈F, vertex-switch on the even edge set F\{e}; all switched data rational and the equality transforms exactly to θ_e=sum_{i≠e} θ_i<π with all angles strictly positive. Place planar vectors along increasing angle path with given positive norms. Every prescribed edge reproduced. To prove rational nonedges without normalization denominators, set r_i=√(d_i d_{i+1}−g_i²)>0 after switching, and orient ε_i=+1 except long closing edge ε_e=−1. Product Π(g_i+i ε_i r_i)=Π d_i follows from total signed angle zero and telescoping length factors. K=Q(r_i) is real multiquadratic Galois, and all automorphisms extend fixing i in K(i). Applying automorphism and dividing original nonzero product gives exp(−2i Σ flipped ε_i θ_i)=1. Any proper nonempty subset omitting long edge has signed sum strictly in (0,π); including long but omitting any short gives strictly in (−π,0). Thus no proper nonempty flips: all radicals transform in concert under every automorphism. All ratios r_i/r_j rational by fixed-field theorem, hence even products rational (r_j² rational), including K=Q trivial. On any increasing path segment, completed G_uv is real part of product of g_i+i r_i divided by product interior d_j (rational, positive), using telescoping endpoint lengths. Only even radical factors contribute, hence rational. Reverse vertex switches to finish. No independence assumption on radicals. All-zero and collinear limits explicitly handled, so arbitrary cycle length and arbitrary positive rational diagonal valid.

Combining with previously independent PASS six-vertex K222 unique irrational completion, exact smallest order6 holds for all rational symmetric partial PSD problems with arbitrary subsets of diagonals specified. Neither a duplicate Laurent KPI nor blanket rationality for arbitrary K4-minor-free graphs. Bounded priority search only. The author graph-complement proof is correct interpreting v-neighbor in the full complement; direct simplicial argument above avoids notation ambiguity.
