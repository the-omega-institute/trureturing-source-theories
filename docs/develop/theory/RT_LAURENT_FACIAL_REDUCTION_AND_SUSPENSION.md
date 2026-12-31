# Independent audit: Laurent nine-vertex rational PSD counterexample, singularity degree and suspension (2026-12-31)

Verdict: mathematical PASS. Companion of already independently audited and merged #1972, not an additional open-problem KPI. The Dreamer candidate `the companion independent construction` is correct. I independently constructed the coefficient arrays, exact Q(√5) determinant and stress matrices rather than reusing the Dreamer's calculation.

## Scope and standard terminology

The 9×9 literal partial matrix, order (a,b,c,d,e,f,p,q,r), is the one in the merged Laurent counterexample #1972. The base B(x) is a symmetric 6×6 matrix: first block [[1,x],[x,5]], lower block diagonals 3, cd=x−2, ef=x−4, and the four {c,d}×{e,f} entries 1. The C=(I_6|D) matrix has D columns (1,0,1,0,1,0)^T, (0,1,0,−1,0,0)^T, (0,1,0,0,0,−1)^T. The unique PSD completion is G=Cᵀ B(t) C for t=√5, rank 4. The previous proof supplies these facts and the literal mask. Ten unspecified pairs are ab, aq, ar, bp, cd, cq, dp, ef, er, fp.

Standard facial reduction: see Tanigawa, *Singularity Degree of the Positive Semidefinite Matrix Completion Problem*, arXiv:1603.09586v2, §2, §3.1, DOI 10.1137/16M1069262. Singularity degree is minimum number of facial-reduction steps to reach strict relative feasibility of the SDP on its minimal face. This is the singularity degree of this literal input, not a characterization of the maximum over its graph. Each reducing symmetric matrix has nonnegative quadratic form on the current face's underlying subspace and zero pairing with the feasible affine constraints. Initial face is S_+^9. The minimal face is S_+(range G), rank 4. For any matrix Z positive semidefinite on a subspace L, trace zero with X positive semidefinite supported in L means each column in range X has zero compressed Z action; this follows by factorizing X and using nonnegative quadratic forms.

## 1. Exactly two facial-reduction steps, not one

Let R=(-D;I_3), a 9×3 rational matrix, and set F_1 = {X≥0: range X⊆ ker Rᵀ} = {Cᵀ B C: B≥0}. R has rank3 from its bottom I_3, CR=0, C has full row rank6, and range Cᵀ=ker Rᵀ. The literal clique norm identities for p−a−c−e, q−b+d, r−b+f show each column r_j of R has its quadratic form r_jᵀ X r_j =0 for every symmetric X satisfying the specified entries, regardless of PSD, since each support is a fully specified clique. W_1=RRᵀ is therefore a valid initial reducing matrix supported on the specified mask, PSD rank3, with zero affine pairing. Its reduction is exactly F_1.

Any initial reducing matrix W is PSD, zero on every unknown pair (otherwise it is not in the range of the entry-projection adjoint), and ⟨W,G⟩=0. Hence GW=0 and range W⊆ker G. Define six-entry vectors u=(-t,1,0,0,0,0)ᵀ, v=(0,0,2,2,−1−t,−1−t)ᵀ. B(t)u=B(t)v=0 by t²=5. Embed u,v into nine entries by appending three zeros, obtaining U,V. G annihilates R,U,V. Columns of N=[R,U,V] are independent: bottom block forces first three coefficients zero, and u,v have disjoint nonzero supports. They span dim kerG=5. Thus W=N H Nᵀ with H symmetric PSD: with any real left inverse L of N use H=L W Lᵀ, and projection NL acts identically on W's range and, by symmetry, row range.

For zero-based H indices, omitted coordinates H00,H11,H12,H22,H34 contribute identically zero to all ten unknown pairs. For remaining coordinates ordered (01,02,03,04,13,14,23,24,33,44), equations W_ij=0 for unknown pairs ordered above form a 10×10 homogeneous linear system M. Its entries are
M_{ij,kℓ}=N_{ik}N_{jℓ} + 1_{k≠ℓ}N_{iℓ}N_{jk}.
Independent exact determinant over Q(t), using pair multiplication (a,b)(c,d)=(ac+5bd,ad+bc) and signed subset-expansion recurrence, is −1200−560t, strictly negative. All ten coordinates therefore vanish. In particular H33=H44=0. PSD implies their entire rows and columns vanish (2×2 minors or Cauchy–Schwarz), including H34. So every initial reducing matrix has range contained in span R and rank at most3. A single step reaching minimal rank-four face would need rank5. In fact the largest possible first reduction has rank3, and W_1 attains it.

After reduction to F_1, all symmetric B satisfying literal constraints are exactly B(x): the specified base entries leave only x,y,z; p·q=1 and p·r=3 give y=x−2,z=x−4. This is an affine linear identity, no further PSD assumptions are used. The positive semidefinite rank-two matrix on the six-space
Z = u uᵀ/(2t) + v vᵀ/(20+4t)
is explicit over Q(t), with both coefficients positive. The two independent vectors u,v have disjoint supports, so rank2. For all real x, direct exact expansion gives
uᵀ B(x) u = 10−2tx = 2t(t−x),
vᵀ B(x) v = (20+4t)x−20−20t = (20+4t)(x−t).
Their scaled sum is zero identically. Thus Z annihilates the entire compressed affine line. To verify it is a genuine constraint-derived facial-reduction coefficient rather than an external extra equation, let A_c be the linear map taking B to the specified entries of Cᵀ B C. Its feasible affine slice is exactly B(0)+R J, with J the block-diagonal matrix of three 2×2 exchange blocks; ker A_c=R J. Since ⟨Z,J⟩=0, Z belongs to range A_c^*. As ⟨Z,B(0)⟩=0, a dual coefficient y representing Z satisfies ⟨y,b⟩=0. All coefficients may be chosen in Q(t) by ordinary row reduction of the rational A_c^* system with Q(t) right-hand side. The compressed matrix is exactly Z. This is a legal second step even though an extension to full 9-space need not be globally PSD. Its reduced underlying dimension is four, and B(t), rank4, is strictly relatively feasible. Hence exactly two steps.

## 2. No all-rational reducing sequence reaches the minimum face

Suppose a rational symmetric six-space matrix Y is PSD and annihilates B(t), which follows from ⟨Y,B(t)⟩=0. Conjugating the matrix identity over Q(t) shows Y B(−t)=0. Their difference B(t)−B(−t)=2t J with J consisting of three invertible exchange blocks; hence Y=0.

For arbitrary finite rational facial-reduction sequences, induct on steps that the current face contains F_1. Initially true. If F contains F_1, any rational reducing W with nonnegative quadratic form on F's underlying subspace has rational compression Y=C W Cᵀ, PSD because F contains range Cᵀ. Its trace against B(t) is ⟨W,G⟩=0, so Y=0 as above. Consequently ⟨W,X⟩=0 on *all* of F_1; the reduced face still contains F_1. This remains true even if some rational reductions remove fewer than three directions, and even allowing arbitrary rational reducing matrices rather than only A^* y. Thus no entirely rational standard facial-reduction sequence can reach the strictly smaller minimal rank-four face. This does not prohibit rational symbolic systems whose algebraic roots are represented indirectly; the claim is about rational exposing matrix entries.

## 3. Integer partial squared distances, universal rigidity, no maximal PSD stress

Use the standard Schoenberg/Laurent suspension correspondence from Laurent, *Cuts, matrix completions and graph rigidity*, Mathematical Programming 79 (1997), 255–283, §5 Eq. (8)–(9), p. 272, [primary PDF](https://pure.uvt.nl/ws/portalfiles/portal/1215894/Matrix.pdf). For every vertex i of the original graph add an edge oi with squared length d_oi=G_ii, and for each specified original edge ij set d_ij=G_ii+G_jj−2G_ij. Given any Euclidean realization, translate the anchor o to zero; polarization gives G_ij=(d_oi+d_oj−d_ij)/2 on every pair. Conversely every PSD completion produces a Euclidean realization anchored at zero. This correspondence is exact in arbitrary embedding dimension and for rational entries. Thus our unique rank4 Gram yields a unique squared-distance completion, universal rigidity, minimal embedding (and affine-span) dimension precisely four; all ten unknown squared distances are irrational.

Independently computed literal upper triangle, order (o,a,b,c,d,e,f,p,q,r):
```
o: 1 5 3 3 3 3 9 8 8
a: ? 4 4 4 4 8 ? ?
b: 8 8 8 8 ? 3 3
c: ? 4 4 4 ? 13
d: 4 4 ? 17 13
e: ? 4 13 ?
f: ? 13 17
p: 15 11
q: 4
```
All diagonal entries zero. 35 specified offdiagonal entries, ten free entries. In particular d_ab=6−2t.

For the universally rigid bar framework, equilibrium stress S is symmetric, zero at nonedges and satisfies S1=0, SP=0 where rows of P are vertex coordinates. The standard suspension stress correspondence is also in Laurent–Varvitsiotis, *Positive semidefinite matrix completion, universal rigidity and the Strong Arnold Property*, arXiv:1301.6616, §4.2 around Definition 4.9, subsequent lemma, primary DOI 10.1016/j.laa.2014.03.015. Explicit direct proof: if W is its 9×9 non-anchor principal block, row-sum balance uniquely forces S= T W Tᵀ where T has top row −1ᵀ and bottom I_9. Then rank S=rank W and S≥0 iff W≥0, since T has full column rank and the principal block of S is W. Nonedge constraints are exactly W_ij=0 on the ten unknown pairs. Translating anchor to origin, SP=0 iff W P' =0 on rows P' of original vertices, equivalently W G=0 since G=P'P'ᵀ and rank P'=4. Thus any equilibrium PSD stress has rank≤3 by §1, and lifting W_1 gives exact rank3. The usual maximal rank would be 10−4−1=5. This instance is nongeneric; no conflict with generic universal-rigidity stress characterizations. Universal rigidity without maximal PSD stress and high singularity degree are known general phenomena, so we claim only the exact concrete simultaneous integer-distance/rational-obstruction/singularity-degree properties of this previously constructed witness, not a novel general rigidity principle.

## Independent exact replay

`the companion independent construction`: reconstructed C,N,B(t), checked all 45 entries GN=0, all 50 omitted coefficients zero, recovered exact determinant (-1200,-560), separately checked all coefficients of the two quadratic forms and their trace cancellation, W_1 support, literal 35 integer edge lengths, ten free irrational squared distances, exact suspension stress balance and equilibrium. No floating arithmetic. Algebraic positivity/rank and induction are proved above. Prior sources independently checked: Tanigawa arXiv:1603.09586 §2–3, Laurent 1997 Eq. (8)–(9) directly, Laurent–Varvitsiotis 2014 §4.2. No remote writes, no Lean claim.

## Explicit lifted second-step certificate (optional stronger arithmetic attachment)

To remove any need even for abstract row reduction, scale Z by the positive L=20+4t. Then Z'= (2+2t)u uᵀ+v vᵀ because L/(2t)=2+2t. Write λ=8, μ=12+4t, so λ+μ=L. For arbitrary symmetric B, set X=CᵀBC. The exact linear functional ⟨Z',B⟩ is the following expression in *specified* entries of X only:

(2+2t)(5 X_aa+ X_bb) + 4(X_cc+X_dd) + (6+2t)(X_ee+X_ff)
 −4(1+t)(X_ce+X_cf+X_de+X_df)
 −λ X_pq −μ X_pr + L(X_bc+X_be)
 −λ(X_ad+X_de) −μ(X_af+X_cf).

Indeed the original free contribution is −L B_ab+λ B_cd+μ B_ef. The formula replaces it by −λ(B_ab−B_cd)−μ(B_ab−B_ef). Since X_pq=B_ab+B_bc+B_be−B_ad−B_cd−B_de and X_pr=B_ab+B_bc+B_be−B_af−B_cf−B_ef, the displayed expression follows. As all its entries are prescribed, this is identically zero on the original affine partial matrix: its exact value is checked by the literal assigned integers and t²=5. Let W₂ be the 9×9 symmetric matrix having diagonal coefficients as displayed and half the displayed coefficient in each offdiagonal position, with all other entries zero. Then W₂ is explicitly in Q(t), support restricted to specified positions, ⟨W₂,X⟩=0 on the original affine constraints, and C W₂ Cᵀ=Z'. Thus W₂ is positive semidefinite on F_1's underlying six-space and has relative rank2. This is an explicit genuine second-step exposing matrix, not an assertion that W₂ is globally PSD. The companion replay checks every one of the 36 compressed entries.
