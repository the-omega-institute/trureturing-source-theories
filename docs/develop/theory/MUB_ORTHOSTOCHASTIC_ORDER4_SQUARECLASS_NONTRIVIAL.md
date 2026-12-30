# Radical squareclass classification of all positive rational naive order-four matrices

This gives an exact arithmetic closure of every nontrivial normalized squareclass branch of the still-open order-four clause of Chen–Dey Question5 (arXiv:2001.10691v1 §3 and §5), equivalently Chterental–Đoković Problem6.2 (arXiv:0708.4051v1). The protected order-five result `ChenDeyNaiveEquationsFive` explicitly leaves order four open. It complements the proved real boundary and residual plane theorems, and does not settle unrestricted strictly positive real B. It is valid over any subfield K of R of characteristic zero, with entries B in K, and the real orthogonal lift need not lie in K.

## 1. Squareclass normalization and complete finite pattern classification

Write X_ij=√B_ij>0 for a strictly positive 4×4 doubly stochastic B, and assume all naive row and column signed radical zero-sums. Let g_ij=[B_ij] in the F₂-vector space of positive squareclasses of K. Distinct squareclasses have linearly independent square roots over K: for the finite classes in a relation, choose a basis of the generated squareclass subgroup; adjoining their square roots gives a multiquadratic extension with independent basis monomials and all sign-flip Galois automorphisms. Equivalently, averaging a relation against each sign character isolates its coefficient. Multiplication of radicands by squares in K contributes only a nonzero coefficient in K. Consequently any signed zero-sum of four positive radicals partitions the four terms into squareclasses, and within each class the signed positive numerical terms must sum to zero. No class can occur just once. There are only two possible patterns: one identical class at all four positions; or two distinct classes appearing twice each, in which case the two actual positive terms in each class are exactly equal. This applies to the four products X_ij X_ik in any column-pair relation (radicands B_ij B_ik), and analogously to row pairs.

The squareclass gauge
h_ij=g_ij+g_i0+g_0j+g_00
makes the first row and first column identically zero. For a pair of rows, the normalized squareclass differences h_ij+h_kj differ from the original radical classes by a constant depending only on the pair of rows. Thus the class partitions, including the equal-actual-magnitude consequence in two-class cases, are unchanged. The same holds for columns. In particular comparing row i to row0, its normalized profile is either all zero, or has exactly two equal nonzero classes and two zeros (one zero necessarily at column0). Similarly for every column.

The entire last-three-by-last-three normalized squareclass block now has every row and column either zero, or exactly two equal nonzero entries. If two nonzero rows have different missing positions among the three columns, write their common nonzero classes as u,v. Their difference has the three entries u,v,u+v in some order. The naive row-pair pattern, including its zero first position, requires this difference to have either no nonzeros or exactly two equal nonzeros. Since u,v are nonzero, this forces u=v. If two nonzero rows have the same missing position, then every column in their support has nonzero entries in both rows, and its column-profile pattern forces these entries equal. Thus all nonzero rows have the SAME nonzero class h.

No one-row support is possible because it would leave a singleton nonzero in a column. If exactly two nonzero rows occur, their supports must coincide, since distinct supports would leave singleton nonzero columns. This is exactly a 2×2 rectangle of class h. If all three rows are nonzero, there are six nonzero positions, every supported column has two, and each row and column misses one position. Thus the missing positions form a permutation matrix; after permuting the last three rows and columns, the support is exactly the offdiagonal of that 3×3 block, every entry of class h. These and the zero normalized matrix exhaust all possible patterns. This proof is independent of the rank of the squareclass group.

## 2. Rectangle class pattern always has an actual real orthogonal lift

Permute rows and columns to order the two row groups and column groups of the nonzero normalized rectangle. Thus the two groups each have size two, and the normalized nonzero class only occupies the bottom-right 2×2 block. For any top row i and bottom row j the row-class difference takes two equal zero classes in the left columns and two equal nonzero classes in the right columns. Therefore actual positive magnitude products agree within each column group:
 X_i0 X_j0 = X_i1 X_j1,
 X_i2 X_j2 = X_i3 X_j3.
Consequently every row in the top group has the same positive coordinate ratio in the left columns, and every bottom row has reciprocal ratio there. Likewise in the right columns. Hence every magnitude block is positive rank one, and the unit column-side vectors in the left blocks are swaps of one another, as are those in the right blocks. Applying the analogous column-pair equal-product relations gives reciprocal row-side ratios in the top blocks and likewise the bottom blocks.

More explicitly, write J(w₀,w₁)=(w₁,w₀) for the swap of a positive real unit two-vector. There exist positive unit two-vectors u,v,r,s and positive block Frobenius norms A,B,C,D such that the actual magnitude matrix is
 X=[[A u r^T, B (Ju) s^T],
    [C v (Jr)^T, D (Jv)(Js)^T]].
This is just the positive rank-one normalization of each block, with the previously established swapped ratios. Squared row and column totals over each two-row/two-column group give
 A²+B²=C²+D²=A²+C²=B²+D²=2.
Thus C=B, D=A by positivity and A²+B²=2.

The first top-row square sum is A²u₀²+B²u₁²=1, while u₀²+u₁²=1. Subtracting the average with A²+B²=2 gives (A²−B²)(u₀²−u₁²)=0. The same argument for the bottom row group and both column groups gives the corresponding constraints for v,r,s.

If A=B, then all block norms equal one. Define w⊥=(w₁,−w₀) for each unit positive two-vector. The real matrix
 U=[[u r^T, u⊥ s^T],
    [v (r⊥)^T, v⊥ (s⊥)^T]]
has entrywise absolute magnitudes exactly X. Its top-row block Gram is uu^T+u⊥(u⊥)^T=I₂; similarly below. Its cross-block Gram vanishes because r^T r⊥=s^T s⊥=0. Thus U is a genuine orthogonal lift.

If A≠B, all four unit profiles u,v,r,s have equal positive coordinates 1/√2. Every magnitude entry in a block is therefore A/2 or B/2 in the respective diagonal and offdiagonal blocks. Let H be the ordinary normalized real order-two Hadamard matrix, with all absolute entries 1/√2. Put λ=A/√2, μ=B/√2, so λ²+μ²=1. Then
 U=[[λ H, μ H],[μ H, −λ H]]
is orthogonal and has exactly the required absolute entries. Thus the nontrivial rectangle squareclass branch is completely orthostochastic.

## 3. Offdiagonal three-by-three class pattern always has an actual real lift

After the described row and column permutations, the normalized squareclass h occurs on i≠j among the last three indices, and no other position. Write a=X₀₀>0. For row0 versus row i>0, two squareclass-zero positions are 0 and i and their products are equal:
 a X_i0 = X_0i X_ii.
For column0 versus column i the corresponding equality is
 a X_0i = X_i0 X_ii.
Positivity yields X_i0=X_0i=:b_i>0 and X_ii=a. For rows i≠j>0 the equal nontrivial-class products at columns i,j give aX_ji=aX_ij, hence X is symmetric. Their equal zero-class products at columns0,k, with k the remaining last-three index, give
 b_i b_j=X_ik X_jk.
The row0 versus row i nontrivial-class equality at its complementary columns j,k gives
 b_j X_ij=b_k X_ik.
Multiplying this by b_i and using symmetry shows all three quantities b_i b_j X_ij equal one positive constant C. Substitution into b_i b_j=X_ik X_jk yields
 C²=(b_i b_j b_k)².
Therefore C=b₁ b₂ b₃ and X_ij=b_k for distinct i,j>0. In ordinary order the exact matrix is
 X=[[a,b₁,b₂,b₃],[b₁,a,b₃,b₂],[b₂,b₃,a,b₁],[b₃,b₂,b₁,a]].
The squared row sum is a²+b₁²+b₂²+b₃²=1. The standard real quaternion left-multiplication matrix of the unit quaternion a+b₁ i+b₂ j+b₃ k has precisely these absolute entries, and is orthogonal by multiplicativity of the quaternion norm. This gives a genuine lift, including arbitrary positive a,b_i satisfying the unit equation. No complex phase or irrational sign lift is assumed beyond a real orthogonal matrix.

## 4. Consequences and precise remaining problem

Combining Sections1–3, any strictly positive naive B over any subfield K⊂R for which a normalized squareclass h_ij is nonzero is orthostochastic. In particular every positive rational counterexample must satisfy
 [B_ij]=[B_i0]+[B_0j]+[B_00] for every i,j.
Equivalently the normalized ratios B_ij B_00/(B_i0 B_0j) are positive squares in K. This is exactly the square-gauge residual: (B_{ij}=ρ_i κ_j c_{ij}²) for some positive ρ_i,κ_j,c_ij in K, e.g. ρ_i=B_i0, κ_j=B_0j/B_00 and c_ij their positive square-root ratios. The actual magnitude matrix factors by positive row and column scalings from a K-valued matrix C. The naive equations then become weighted signed scalar products of the entries of C (with weights κ_j across rows and ρ_i across columns). The orthogonal global lift is still required; no proof of sufficiency in this residual is given. Over K=R the squareclass group is trivial, so the result does not close arbitrary positive real B. For any specific finite real data, the same reduction can be applied to its finitely generated entry field K, without assuming rationality or algebraicity.

The standalone exact finite replay checks the complete pattern classification for squareclass vector spaces F₂^r, r=1,2,3 (in fact the written proof works for any dimension), actual rectangle sign constructions on positive rational unit profiles and scalar block rotations, and the offdiagonal pattern's quaternion Gram. An independent finite scan of positive rational B with common integer denominator m≤30 tested 8,691 column-compatible panels, 7,153 of them also row-compatible, all globally liftable. This scan is a finite diagnostic and not used as evidence for the general residual. No rational counterexample or full order-four conclusion is claimed.
