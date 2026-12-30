# Complete classification of all-dependent quaternionic H³ MUB quartets

**Theorem.** Every four pairwise mutually unbiased quaternionic line bases in H³ such that each of its four triples contains a right-linearly dependent selection of three rays is equivalent, up to one quaternionic unitary, right ray rephasings and ray/basis permutations, to the normalized three-parameter family in Chterental–Đoković, Example 5.6, *On orthostochastic, unistochastic and qustochastic matrices*, Linear Algebra Appl. 428 (2008), arXiv:0708.4051, pp.27–28. Conversely every member of that family is all-dependent. This completely settles the all-dependent stratum of their publicly posed Problem 6.3 (classification of all maximal H³ MUB sets). It does not rule out all-independent or partially dependent quartets, classify maximal triples, or settle the dimension-six complex MUB problem. Primary literature context: MacGregor, Hexagon 2612.01010v2, Corollary 8 proves maximum four and explicitly leaves quartet classification open (p.16); the known family and its existence are credited to Chterental–Đoković, not claimed here as novel. The new part is its exhaustiveness under the stated dependence hypothesis.

## 1. All dependence gives one common row-transposition reflection

Normalize one actual basis to A=I. Every other quaternionic order-three MU basis has diagonal-Fourier ray form D_(p^U)F, U=B,C,D, with unit quaternion rows p^U, by the primary order-three quaternionic Hadamard normal form. At A, three relative Hopf-dot profiles g^{UV}_l=ν(p^U_l)·ν(p^V_l) (ν(p)=p i conj p) are pairwise centered-collinear by MacGregor's literal shared-label area identity (Lemma1). The actual dependent-triple criterion (ibid. Lemma3) says each of the three profiles repeats a row pair because every face containing A is dependent.

If some profile is nonconstant, its repeated row pair r,s is unique; by centered-collinearity each other nonconstant profile repeats the same row pair and each constant one repeats it automatically. If all profiles are constant choose any r≠s. This includes pure profiles and does not assume the previous no-pure limit theorem. The primary repeated-row criterion then says the three actual equilateral unit quaternion vertex sets
 T_U={p^U_r ω^j conj(p^U_s):j∈F3}
intersect pairwise. Here ω is the primitive complex cubic root. Three such equilateral sets with pairwise shared vertices have a common vertex: choose one vertex from each pair intersection. If two coincide, it is already common. Otherwise the three chosen vertices are distinct, each two lie in one equilateral set, and their real pairwise inner products are −1/2. Their sum has squared norm zero, hence equals zero. Each set containing two must therefore have the third as its remaining vertex (the sum of its own three vertices is zero). Thus all share a vertex z.

Independently cyclically shift the Fourier column labels of each external frame so p^U_r conj(p^U_s)=z: multiplying its row p^U_l by ω^(l k_U) implements a column shift, and invertibility of r−s mod3 permits the desired exponent. Apply a common diagonal unitary multiplying row r on the left by conj z, fixing coordinate rays. Then p^U_r=p^U_s for all U. Finally permute the three coordinate rows so r,s become 0,1. Every permutation of F3 is affine, so row permutation of F is a column permutation plus right phases; the normalized Fourier-diagonal form and equality of the chosen two row coefficients are preserved. Thus the ordinary real reflection S swapping coordinate rows0,1 and fixing row2 preserves all four actual ray bases.

Let m=(e0−e1)/sqrt2 be the common unit minus vector; the plus space is H² with unit coordinate vectors u=(e0+e1)/sqrt2 and e2. Each basis has one fixed ray in the plus space and one transposed pair, of the form
                  (g_i+m)/sqrt2, (g_i−m)/sqrt2
with g_i a unit plus vector, i=0,1,2,3 labeling A,B,C,D. For A this is immediate. For each externaI normalized Fourier row, the ray with Fourier index1 has minus coefficient p_0(1−ω)/sqrt6 of squared norm1/2; right multiplying by its normalized quaternion inverse makes its minus coefficient +1/sqrt2. The reflected ray has same plus vector and opposite minus sign. Its fixed ray (Fourier index0) lies in the plus space. The fixed ray is the unique plus quaternionic line orthogonal to g_i because these three rays form an orthonormal basis. This establishes the precise reflection decomposition without a shared physical complex orientation assumption.

## 2. Complete Gram normal form of the four plus complements

Pairwise MU of the two transposed rays from different bases gives |<g_i,g_j>±1|²/4=1/3. Subtract and add to obtain Re<g_i,g_j>=0 and |<g_i,g_j>|²=1/3. Thus the quaternionic Hermitian Gram G of the four actual plus complements has diagonal 1 and purely imaginary offdiagonal entries of squared norm1/3. Its rank is at most two (plus space dimension2) and its real traces satisfy tr G=4,tr G²=4+12/3=8. By the standard real eigenvalues of quaternionic Hermitian matrices and the Cauchy bound, rank is exactly two and its nonzero eigenvalues both equal two. Hence K=G−I satisfies K²=I.

Expand K=i M_1+j M_2+k M_3 with real 4×4 skew-symmetric coefficient matrices M_r. Comparing the imaginary quaternion components of K²=I shows [M_1,M_2]=[M_2,M_3]=[M_3,M_1]=0. A commuting family of real skew-symmetric matrices is simultaneously orthogonally block diagonalizable into common real two-dimensional rotation blocks and possible zero directions: complexify, use simultaneous orthonormal diagonalization of commuting normal matrices, and pair conjugate joint characters to obtain these real planes. In real dimension four its linear span has dimension at most two (at most two nonzero common rotation blocks, each with a single real coefficient). Hence M_1,M_2,M_3 are linearly dependent over R, so all imaginary entries K_ij lie in one common real plane in Im H. If their span is one-dimensional, choose any containing plane.

Right multiply simultaneously all g_i and m by one unit quaternion q; this merely rephases every transposed basis ray and changes G to conj(q) G q. Conjugation acts as all SO(3) rotations on imaginary quaternions, so arrange the common plane to Span(i,j) and the normalized first offdiagonal edge to i. Define H_ij=sqrt3 K_ij; these are unit planar imaginary quaternions for i≠j, H_ji=−H_ij. Put
 H_01=i, H_02=A_axis, H_03=C_axis.
Every unit planar axis admits the angle form u(θ)=exp(kθ)i, satisfying u(α)u(β)=−exp(k(α−β)) and u(α)u(β)u(γ)=−u(α−β+γ). Choose the unit planar B_axis so H_12=−i B_axis A_axis (explicitly B_axis=−i H_12 A_axis). This is always a unit planar quaternion by the triple product identity.

The (0,1) and (0,2) entries of K²=I give exactly
 A_axis H_12+C_axis H_13=0,   i H_12−C_axis H_23=0.
Since H_13,H_23 are unit planar, or by direct quaternion multiplication with the displayed angle identity, these force
 H_12=−i B_axis A_axis,
 H_13=i B_axis C_axis,
 H_23=−A_axis B_axis C_axis.
For example if A_axis=u(α), B_axis=u(β), C_axis=u(γ), then H_12=u(α−β), H_13=−u(γ−β), H_23=u(α−β+γ), which solve the two equations uniquely (left multiplication by C_axis is invertible). This derives the full Gram of the four plus vectors from precisely three planar unit axes, including all collinear or sign-degenerate cases of that plane.

## 3. Literal identification with the published Example 5.6 family

Form three unit quaternion cubic roots
 a=−1/2+(sqrt3/2) A_axis,
 b=−1/2+(sqrt3/2) B_axis,
 c=−1/2+(sqrt3/2) C_axis.
They are exactly permitted parameters of Chterental–Đoković Example5.6, orthogonal in imaginary part to k. Choose unit quaternions λ,μ with λ i conj λ=A_axis, μ i conj μ=C_axis; then λ ω conj λ=a, μ ω conj μ=c. Their published frames are I,F,A(a,b,c)/sqrt3,B(a,b,c)/sqrt3 with literal unnormalized matrices
 A(a,b,c)=[[1,1,1],[1,a,a²],[b,ba²,ba]],
 B(a,b,c)=[[1,1,1],[1,c,c²],[conj b,conj b c²,conj b c]].
Their ray-diagonal Fourier forms are respectively p=(λ,λ,bλ) and q=(μ,μ,conj b μ), since right multiplication of each column by conj λ or conj μ gives exactly the displayed entries. These frames preserve the row0,1 swap reflection, and the published theorem verifies their pairwise MU.

In the same plus coordinate basis (u,e2), the normalized plus vectors of this known family are exactly
 g'_0=(1,0),
 g'_1=(i/sqrt3,−i sqrt(2/3)),
 g'_2=(A_axis/sqrt3,−b A_axis sqrt(2/3)),
 g'_3=(C_axis/sqrt3,−conj b C_axis sqrt(2/3)).
For the Fourier index1 ray use β=(1−ω)/sqrt3 (unit), so its normalized right phase is conj β for F, conj β conj λ for A and conj β conj μ for B. The complex identities (1+ω)conj β=i and ω² conj β=−i are exact. Projecting and multiplying by sqrt2 yields the displayed plus vectors.

Their Gram first row is i,A_axis,C_axis divided by sqrt3. The other normalized edges are obtained by literal quaternion multiplication:
 sqrt3 <g'_1,g'_2>=−i(1+2b)A_axis/sqrt3=−i B_axis A_axis,
 sqrt3 <g'_1,g'_3>=−i(1+2 conj b)C_axis/sqrt3=i B_axis C_axis,
 sqrt3 <g'_2,g'_3>=−A_axis(1+2b)C_axis/sqrt3=−A_axis B_axis C_axis,
where (conj b)²=b since b³=1. These agree entrywise with the forced Gram in Section2, including all signs.

Equal quaternionic Gram matrices imply a right-linear isometry taking each g_i to g'_i: define it on quaternionic linear combinations, and equality of Gram ensures the same squared norm for any relation so the map is well-defined and isometric. Both spans are the actual two-dimensional plus space (rank G=2), so this is a quaternionic unitary of the plus space. Extend it by carrying the common minus unit vector m (after its harmless common rephase) to the example's common minus unit vector. It maps every actual transposed pair of rays to the corresponding example pair and every fixed plus ray to the corresponding unique perpendicular plus quaternionic line. This is a single common unitary equivalence of the four labeled bases up to allowed rephasings and label operations.

Conversely every published Example5.6 quartet has these common reflected decompositions, so each basis supplies one fixed ray in the same plus space H². Selecting the fixed ray from any three bases produces three quaternionic-linearly dependent rays, including the triple not containing I. Hence the entire family is all-dependent.

This is the claimed exhaustive all-dependent classification. It is distinct from the prior proof excluding all-dependent LIMITS of all-independent quartets: here actual all-dependent quartets are allowed and classified exactly. The companion exact replay checks the generic quaternion Gram identities and the planar angle product rules symbolically, not a numerical parameter sample. The literature's Problem6.3 remains broader because other dependence patterns and possible maximal triples are not addressed.
