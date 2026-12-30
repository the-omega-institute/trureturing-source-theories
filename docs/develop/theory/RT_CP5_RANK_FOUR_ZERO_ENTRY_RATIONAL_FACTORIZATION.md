# Rank-four order-five rational completely positive matrices with a zero entry

## The theorem and its place in the full order-five question

Every A∈CP₅∩Sym₅(Q) of rank four that has at least one zero entry has a nonnegative rational Gram factor. The proof uses an exact rationality lemma for a 2×2 positive-semidefinite order interval with arbitrary rational affine inequalities. It does not require that A have an exceptional exposing copositive ray. Together with the earlier positive-definite arbitrary-zero and rank-four strictly-positive proofs, and the prior rank≤3 theorem, this fills the final stratum of the order-five existence question. The combined conclusion is pending independent review of those earlier notes and this proof; no separate overlapping scientific KPI is claimed.

The public order-five problem is explicitly current in Lluis Eriksson, *Disproof of the Rational Completely Positive Factorization Conjecture, Cubic-Field Galois Obstruction, and Positive Resolution for Rank at Most Three*, v2, 28 December 2026, §7, item 2, PDF p.19, https://airr.science/papers/ARR-2026-3FW443B13483D80D/versions/v2/ARR-2026-3FW443B13483D80D-v2.pdf, DOI 10.5281/zenodo.25744985. It asks whether a rational CP matrix of order five or six can fail to have a rational factor. In particular it explicitly says that its Proposition6.1 does not cover irrational Hildebrand exposure or every singular/zero-entry order-five boundary. Our new full order-five positive answer is distinct from (and stronger than) the earlier Pfeffer–Samper Problem6.3 on ∂CP₅∩int(DNN₅), interpreted with unrestricted width. The literal five-column rational-weighted condition is false already by prior Horn example and known at-most-two square-factor theorem; no new KPI for that negative statement. The all-order rational CP conjecture was already disproved by earlier 2026 work (Shitov/Holden, the latter formally checked by Stepaniants; later Eriksson order35); no general-order positive claim is made. Targeted current primary searches found Eriksson's explicit unresolved n=5/6 statement and no subsequent full order-five settlement, subject to independent scholarly novelty review.

## 1. Rational feasibility of a 2×2 PSD order interval

**Lemma.** Let U∈Sym₂(Q) be positive definite and P a polyhedron in Sym₂(R) described by finitely many rational affine linear inequalities and equalities. If
`F={Y∈P : Y⪰0, U−Y⪰0}`
is nonempty, then it contains a rational symmetric matrix.

Choose a feasible Y₀ simultaneously maximizing the ranks of Y and U−Y among feasible points. To do this, pick one point maximizing each respective rank and average the two. For PSD matrices the kernel of their sum is the intersection of their kernels, so neither rank decreases relative to its own maximizer; both attain their maxima. Convexity preserves all constraints.

If either block has rank zero, Y₀ is 0 or U, itself rational. If both have rank two, choose a rational point close to Y₀ in the rational affine subspace defined by the equalities and all affine inequalities tight at Y₀; the remaining inequalities are strict there and stay so nearby, and both matrices stay positive definite. A consistent rational affine system has a rational particular solution and rational basis of directions by Gaussian elimination, giving the required density. This resolves these cases.

Otherwise at least one block has rank one. Swap Y↔U−Y if necessary (the transformed affine constraints are rational), so Y₀ is rank one. Define H as the affine subspace defined by the given equalities and every inequality tight at Y₀. Near Y₀ inside H, all original affine constraints hold. Also tr(Y)>0 and tr(U−Y)>0 near Y₀ when neither block is zero.

* If U−Y₀ is positive definite, it remains so near Y₀. There cannot exist a nearby point Y∈H with det Y>0: its trace is positive, so Y would be positive definite too, contradicting the maximal rank-one choice of Y₀. Hence det(Y)≤0 locally on H, and det Y₀=0.

* If both blocks have rank one, U^{-1/2}Y₀U^{-1/2} is PSD rank one and its complement is PSD rank one. Its nonzero eigenvalue equals one, giving tr(U^{-1}Y₀)=1. Add the rational affine equality tr(U^{-1}Y)=1 to H. For any Y in this refined H,
`det(U−Y)=det U (1−tr(U^{-1}Y)+det(U^{-1}Y))=det Y.`
If a nearby Y∈H had det Y>0, both determinants and both traces would be positive, so both blocks would have rank two and be PSD, again contradicting maximal ranks. Thus det Y≤0 locally on H, with equality at Y₀.

In each rank-one case det Y is a polynomial of degree≤2 with rational coefficients in any rational affine coordinates on H. At the local unconstrained maximum Y₀ on H, its restricted gradient vanishes. The stationary equations are rational affine linear equations, consistent because of Y₀. They admit rational solutions arbitrarily close to Y₀. The polynomial det Y is constant on the affine stationary solution set: its gradient is affine, so along the segment between any two stationary solutions it vanishes everywhere, and the polynomial value is constant. Its value is therefore exactly det Y₀=0 on that set. Choose a rational stationary solution Y* sufficiently close to Y₀. It satisfies all original affine constraints, has determinant zero and positive trace, so is PSD rank one. In the first case U−Y* remains positive definite; in the second its determinant is also zero and trace positive, so it is PSD rank one. Thus Y*∈F∩Sym₂(Q).

This proof works even when the affine space H is zero-dimensional, by rational elimination. It uses the special complementary pair Y and U−Y of order two, not a claim for arbitrary rational semidefinite feasibility. It is also not an appeal to density at a singular spectrahedral boundary: exact determinant stationarity provides the rational affine locus.

## 2. Every missing entry splits the actual order-five factor by support

If a diagonal entry is zero, PSD gives the entire corresponding row and column zero. Delete it, obtaining a rational CP matrix of order at most four, and apply the established rational CP theorem for order≤4; append a zero row to the factor.

Now all diagonal entries are positive and some offdiagonal A_{ij}=0, i≠j. In any real CP factor A=Σ b bᵀ, the products b_i b_j are nonnegative and sum to zero, so every b has b_i=0 or b_j=0. Also b∈L=range A because every kernel vector of A is orthogonal to every factor (the squared contractions sum to zero). L is a rational four-dimensional subspace of R⁵ as A is rational.

Partition factors into those with b_j=0 and those with b_i=0, assigning a factor meeting both conditions arbitrarily to one of them. This gives real PSD nonnegative matrices A₁,A₂ summing to A, with ranges in W₁=L∩{x_j=0} and W₂=L∩{x_i=0}. Each is supported on at most four actual coordinate labels.

The coordinate restrictions x_i and x_j are nonzero and independent linear forms on L. Indeed if x_i vanished on L, evaluating at the ith column of A gives A_ii=0; similarly for j. If x_i=c x_j on L, evaluating at the jth column gives 0=A_ij=c A_jj and hence c=0, again impossible. Thus W₁ and W₂ have dimension three, their intersection W₀ has dimension two, and their sum is L.

Choose a rational basis S of L adapted to these rational subspaces, arranged (one vector in W₁ outside W₀, two W₀ basis vectors, one vector in W₂ outside W₀). In this basis W₁ has last coordinate zero and W₂ first coordinate zero. Let S also denote the 5×4 basis matrix, and let P_S=(SᵀS)^{-1}Sᵀ be its rational left inverse. Define G=P_S A P_Sᵀ∈Sym₄(Q). It is positive definite, since A is positive definite on its range and P_Sᵀ sends nonzero four-vectors to nonzero vectors of L; we have A=S G Sᵀ. In this basis the original real factor partition shows that G must have the literal block form
`G = [[a,uᵀ,0],[u,R,v],[0,vᵀ,b]]`
with a,b∈Q_{>0}, u,v∈Q², R∈Sym₂(Q). Here the first/last groups each have size1; the central group has size2. The real lift of A₁ contributes only first/central blocks and the real lift of A₂ only central/last, so necessarily the split has the form
`G₁(X)=[[a,uᵀ,0],[u,X,0],[0,0,0]], quad G₂(X)=[[0,0,0],[0,R−X,v],[0,vᵀ,b]].`
The original factor partition gives some symmetric real X for which both matrices are PSD and the ambient matrices S G_i(X) Sᵀ are entrywise nonnegative. These nonnegativity requirements are finitely many rational affine linear inequalities on the three entries of X; they include every ambient matrix entry, not merely the adapted basis entries.

## 3. Schur-complement reduction to the exact lemma

Since a,b>0, ordinary Schur complements give
`G₁(X)⪰0 ⇔ X−uuᵀ/a⪰0,quad G₂(X)⪰0 ⇔ R−X−vvᵀ/b⪰0.`
Set Y=X−uuᵀ/a and U=R−uuᵀ/a−vvᵀ/b. U is rational positive definite: it is the Schur complement in positive-definite G of its diagonal two-exclusive-coordinate block diag(a,b) (permute these two coordinates first). Thus both PSD conditions are exactly 0⪯Y⪯U. Ambient entrywise nonnegativity becomes rational affine constraints on Y. The real original factor partition gives nonempty feasibility, so §1 gives a rational Y* and hence rational X*. Both G₁(X*) and G₂(X*) are rational PSD, and both A₁*=S G₁(X*)Sᵀ and A₂*=S G₂(X*)Sᵀ are rational PSD and entrywise nonnegative. Their sum is A. By construction the first has zero jth row and column (range W₁), and the second zero ith row and column (range W₂).

The surviving four-coordinate principal matrices are rational DNN of order four, hence CP by the classical Maxfield–Minc equality CP_n=DNN_n for n≤4. They are completely positive over Q by Shaked-Monderer–Dür–Berman, *Complete positivity over the rationals*, Pure Appl. Funct. Anal. 3(2018), 681–691; this result is explicitly restated by original authors Berman–Shaked-Monderer, *Completely positive matrices over sets*, Commun. Optim. Theory 2025, Article 23, Theorem2.7(b) and following discussion, https://cot.mathres.org/issues/COT202523.pdf, DOI 10.23952/cot.2025.23. On order≤4 every graph is an NLOC (no odd cycle of length above three) graph and thus satisfies that theorem. Insert zero rows at the missing coordinate and concatenate the rational factors of A₁*, A₂*. This is a finite rational nonnegative Gram factor of A. No assumption on the kernel's sign pattern or exceptional exposure was used.

## 4. Full theorem composition, conditional on independent audits

The earlier all-SPD theorem covers rank5 (including arbitrary zero patterns), using the actual Hildebrand and prior Horn exposure results and exact graph-relative copositive completion. The earlier rank-four strictly-positive theorem covers rank4 with no zero entry by the relative kernel-cone inertia and exact rational one-parameter graph lifts. The present theorem covers every other rank4 case. Rank≤3 is the prior theorem of Eriksson v2 Theorem1.3 (and rank≤2 previously known by Shaked-Monderer–Dür–Berman). Rank0 is trivial. Thus these disjoint rank/support cases exhaust CP₅, and establish the affirmative order-five question: every rational CP₅ matrix has a rational nonnegative Gram factor. No conclusion for order six or larger, nor fixed width equal to cp-rank, is made. The earlier unrestricted Problem6.3 result and its extensions are overlapping components of this one order-five closure.

## 5. Exact finite controls

The accompanying BigInt replay constructs actual nonnegative balanced factors on four rational normalized kernel sign patterns with missing pairs, partitions each by missing-coordinate support, recovers the exact adapted rational basis and Schur interval without floating point, and verifies both rational reconstructed blocks and zero supports. It also checks the complementary trace/determinant identity and stationary quadratic constancy on rank-one 2×2 panels. Actual hosted V8 PASS: 175 actual rank4 zero-entry matrices, 700 split congruence/reconstruction identities, 175 exact PSD Schur interval checks, 35 stationary panels, 3430 determinant identities. The analytic stationary argument is universal and is not inferred from finite tests. Written-level proof with exact independently reproduced arithmetic; no native Lean claim.
