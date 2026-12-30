# One-sided common balanced cut is sufficient for actual positive order-four orthostochasticity

This closes an entire real strict-positive chart of the public Chen–Dey order-four naive question (arXiv:2001.10691v1 Question5 and §5), not just a special finite panel. Let B be a strictly positive 4×4 doubly stochastic matrix satisfying the naive equations in both directions. Assume that on ONE side (say columns) all six pairs can choose the SAME balanced sign cut of its four coordinate positions. On the other side the six naive witnesses are wholly unrestricted. Then B is orthostochastic. In fact if the diagonal pseudo-Gram below is nonsingular, no row-naive assumptions are needed. The singular case invokes the independently proved duplicate-row/column theorem in `dec31-orthostochastic-duplicate-five-multiple-balanced-proof.md`. Arbitrary positive naive sign patterns without a common balanced cut remain outside the theorem.

## 1. Actual diagonal pseudo-Gram and its necessarily paired spectrum

Write X=√B entrywise positive, so all real row and column squared norms are one. Permute rows to put the common column sign cut in the form K=diag(1,1,−1,−1). The hypothesis means
 X^T K X = E = diag(e₀,e₁,e₂,e₃).
Its trace is zero, since each row has squared norm one and Tr K=0.

If some e_j=0, the corresponding positive unit column lies in the radical of the restriction of K to W=colspan(X): it is perpendicular to all columns in this form and belongs to W, and is nonzero. Since K is nondegenerate on R⁴, W has dimension at most three, and the nonzero radical gives rank E≤2 (the rank of the pulled-back form is precisely dim W−dim radical). Rank one is impossible by trace zero. If rank two, W has dimension three with one-dimensional radical; both zero-diagonal columns lie on that radical line, so their positive unit magnitudes coincide. The duplicate-column theorem gives a lift. If rank zero, write X as two row blocks A,B₀ of size 2×4. The equation A^T A=B₀^T B₀ gives B₀=O A for some real orthogonal O∈O(2): equality of column Grams identifies the two spans isometrically, extending if rank one. The row Gram of A is [[1,t],[t,1]] with t>0 because both rows are positive. The first row (u,v) of O has norm one, and the first row norm of OA gives 1+2tuv=1, thus uv=0. An orthogonal two-by-two matrix with a first row so constrained is a signed permutation. Positivity of the two row blocks rules out negative row signs, hence there are duplicate rows and again a lift.

Assume now E nonsingular. X is then invertible, with E having inertia (2,2) by real congruence. Inverting the equation gives X E⁻¹ X^T=K. Taking its trace, each column squared norm is one, so Σ 1/e_i=0 as well. Thus the monic polynomial with roots e_i has both first and third elementary symmetric coefficients zero: the latter follows from the inverse sum times the nonzero product. It is an even polynomial. Hence the nonzero real multiset of e_i equals {a,b,−a,−b}, a,b>0, including repetitions. Permute columns to E=diag(a,b,−a,−b). Set D=diag(a,b)>0 and let
 G=X diag(D⁻¹/2,D⁻¹/2).
Then G is positive and satisfies G^T K G=K and G K G^T=K.

## 2. Positivity and ordinary norm normalization force block symmetry

Write G in positive 2×2 blocks G_A,G_B,G_C,G_D. The ordinary singular value decomposition and both pseudo-Gram identities give its standard hyperbolic cosine-sine block form; here is a direct proof including a singular offdiagonal block.

Take G_A=U C V^T with C=diag(c₁,c₂), c₁≥c₂≥1, since G_A^T G_A=I+G_C^T G_C. Positivity of G_A implies c₁>c₂ (a positive 2×2 matrix cannot be a scaled orthogonal matrix), and choose the first columns of U,V strictly positive: the leading eigenvectors of the two positive symmetric Gram matrices are strictly positive, matched by the positive matrix G_A. Put S=diag(s₁,s₂), s_i=√(c_i²−1). Since G_B is positive, s₁>0. The identities G_B G_B^T=U S² U^T and G_C^T G_C=V S² V^T give
 G_B=U S W^T, G_C=Z S V^T
for orthogonal W,Z with positive first columns (their leading singular directions are fixed by multiplying the positive blocks by the already positive first columns). If s₂=0, their second columns may have either sign. The identities G_D^T G_D=W C² W^T and G_D G_D^T=Z C² Z^T, with distinct c_i, then give G_D=Z C diag(η₁,η₂) W^T, signs ±1. Positivity forces η₁=1. The cross identity G_A^T G_B=G_C^T G_D yields C S=S C diag η. Thus η₂=1 if s₂>0, and if s₂=0, flip Z's unused second column if necessary, preserving G_C, to absorb η₂. Hence
G=[[U C V^T, U S W^T],
   [Z S V^T, Z C W^T]]
with all four leading columns positive. This establishes the form from the actual positive blocks and covers s₂=0 without any division by s₂.

Recall that X=G diag(D¹/²,D¹/²). Its corresponding ordinary column squared norms are one. Thus
diag(V H V^T)=diag(W H W^T)=(1/a,1/b),
where H=C²+S²=diag(2c₁²−1,2c₂²−1) has distinct diagonal entries. Equality of these diagonals forces corresponding squared first-column entries of V,W equal; their positive first columns are therefore identical. Hence W=V J with J=diag(1,ε), ε∈{−1,1}. Put T=V^T D¹/² and M=T T^T. The four actual X blocks are now
 A=U C T, B₀=U S J T,
 C₀=Z S T, D₀=Z C J T.
The ordinary top two-row Gram is U L U^T with
 L=C M C+S J M J S.
The bottom Gram is Z L' Z^T with L'=S M S+C J M J C=J L J (check the diagonal and the offdiagonal separately, using ε²=1). Therefore it is Z' L (Z')^T with Z'=Z J. Both ordinary row Grams have diagonal (1,1), and positive offdiagonal because every actual X entry is positive. They have the same eigenvalues as L, so their positive offdiagonal values coincide; both equal [[1,k],[k,1]] for k>0. Thus L has distinct eigenvalues.

The leading unit eigenvector ℓ of L can be oriented with first component positive. Its first component cannot be zero: otherwise the first coordinate vector is the trailing eigenvector, whose image under U is a signed (1,−1)/√2, contradicting the positive first column of U. Since U e₁ and Z' e₁ are both positive, and their dot with their respective images of ℓ equals the positive first coordinate of ℓ, both U and Z' must map ℓ to the positive direction (1,1)/√2 of the common row Gram. They can differ only by a sign on the one-dimensional trailing eigenspace. In the row coordinates this is either identity or the swap of two rows (which fixes (1,1)/√2 and negates (1,−1)/√2). Swap the two bottom rows if necessary. This makes Z'=U, i.e. Z=U J, and hence C₀=B₀,D₀=A. The original positive magnitude matrix, after the permitted permutations, is now exactly block symmetric:
 X=[[A,B₀],[B₀,A]].

## 3. Block-symmetric constraints yield an explicit global sign lift

The actual common-cut equation is still X^T K X=diag(D,−D). Its first diagonal block and cross block give
 A^T A−B₀^T B₀=D,    A^T B₀=B₀^T A.
Put P=A+B₀, Q=A−B₀. Then P^T Q=D. Hence P is invertible. Write
 P=[[p,q],[r,s]], Δ=ps−qr≠0, all p,q,r,s>0.
Direct inversion gives
 Q=(1/Δ)[[s a,−r b],[−q a,p b]].
Let X₀=p²+r² and Y₀=q²+s², both positive. The two ordinary column norm constraints of X are
 X₀+(a²/Δ²)Y₀=2,
 Y₀+(b²/Δ²)X₀=2,
because A=(P+Q)/2 and B₀=(P−Q)/2. In particular a²/Δ²=(2−X₀)/Y₀, b²/Δ²=(2−Y₀)/X₀. The difference of the first two ordinary row norm equations is zero and, using precisely these substitutions, factors as
0=(p²−r²)[1−(2−Y₀)/X₀]+(q²−s²)[1−(2−X₀)/Y₀]
 =(X₀+Y₀−2)[(p²−r²)/X₀+(q²−s²)/Y₀].
The factor X₀+Y₀−2 is strictly positive: ||A||_F²+||B₀||_F²=2 by the two ordinary top row norms, and ||A+B₀||_F² adds 2⟨A,B₀⟩>0. Thus the second factor is zero, which after multiplication by X₀Y₀ is precisely 2(p²q²−r²s²)=0. Positivity gives pq=rs.

The product of the two A entries in each column now equals the product of the two B₀ entries in the corresponding column. In fact their difference is one-half (P₀j Q₁j+Q₀j P₁j), which gives a(rs−pq)/(2Δ)=0 for j=0 and b(pq−rs)/(2Δ)=0 for j=1.

Consequently four row pairs of X, namely 01,23,02,13, have their products equal between positions 0,2 and between positions 1,3. For these pairs either of the balanced sign cuts (+,+,−,−) and (+,−,−,+) is allowed. It remains to show the missing pair partition 03/12 permits (+,−,+,−). In the 03 pair the respective sums in the two coordinate groups are
 A₀₀ B₀,₁₀+B₀,₀₀ A₁₀=(p r+(a²/Δ²)s q)/2,
 A₀₁ B₀,₁₁+B₀,₀₁ A₁₁=(q s+(b²/Δ²)r p)/2.
Here B₀ denotes the block, not an index offset. Put k=p/r=s/q>0 (since pq=rs). Then pr=k r², qs=k q², X₀=(k²+1)r² and Y₀=(k²+1)q². Each displayed sum equals k/(k²+1) after substitution of the two column-norm equations. Thus the cut (+,−,+,−) is permitted; row12 has the same products swapped by the block symmetry and hence the same permission.

Now assign the row sign vectors explicitly:
 row0=(+,+,+,+),
 row1=(+,+,−,−),
 row2=(+,−,−,+),
 row3=(+,−,+,−).
The relative signs on complementary row pair partitions 01/23,02/13,03/12 are respectively the three allowed cuts just established. Every actual signed row pair is therefore orthogonal, all row norms stay one, and their entry squares remain B. This completes an actual global lift throughout the nonsingular common-cut chart, with no row-naive assumption used in this case.

By transposition, an original positive naive counterexample cannot have a common balanced cut on either side. This theorem does not assume that common cuts exist for a general positive naive matrix. It is distinct from the prior five-multiple-witness theorem: the present column-side local witnesses may be unique, and all six use a single cut rather than separated matchings. The remaining generic sign-pattern alignment question is open.
