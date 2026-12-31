# Efficient totally-real field realization in literal PSD completion

## Result and scope

Every finite totally real number field F=Q(θ) of degree d admits a literal integer partial symmetric matrix on 8d−2 vertices with exactly one real PSD completion, rank4d−2, whose entry field is F. Every primitive real algebraic θ with all conjugates real can occur up to rational translation/scaling at a single missing entry. No rank restriction is imposed. This generalizes the prior six-vertex quadratic construction (source #2004) beyond multiquadratic fields, including the non-Galois totally-real cubic θ root of X³−4X+1. The separately sealed general bounded-spectrahedron encoding realizes all finite real fields, even those with nonreal conjugates, with a larger O(d²) carrier; see /agent_notes/dec31-psd-completion-universality-fields-proof.md.

Library-first: previous #1972/#1987/#2004 Laurent rational PSD obstruction and multiquadratic field family, verified native QuadraticCompletionFields / QuadraticCompletionFieldPsd and RationalGramAnchor. Actual books ch29-s03-timeless-gram-causality concerns rank-bounded real Gram completion. This is a different arithmetic result, not another claim of solving Laurent's original question. Public priority search included Laurent 2000 §1.3 https://ir.cwi.nl/pub/2111/2111D.pdf, Laurent–Varvitsiotis unique completion framework arXiv:1301.6616, and the general positive-semidefinite interval-of-pencil literature (LAA 2023 https://www.sciencedirect.com/science/article/abs/pii/S0024379523003890). These establish related PSD/rigidity theory, not the literal-mask arbitrary-field construction. Bounded search only; do not count a new public KPI. Rank-constrained ordinary completion algebraic universality is distinct from unrestricted PSD completion.

## 1. Rational trace pencils selecting the exact conjugate

Let σ₀=id,σ₁,…,σ_{d−1}:F→R be the embeddings, θ_i=σ_i(θ) all distinct because θ primitive. Choose a_+,a_-∈F whose signs under σ_i for i≠0 equal sign(θ−θ_i), whereas σ₀(a_+)>0 and σ₀(a_-)<0. This is not a hypothesis: in the rational power basis 1,θ,…,θ^{d−1}, the real coefficient-to-embedding map is a Vandermonde invertible linear transform; the inverse of any desired strict-sign vector belongs to R^d, and rational coefficients are dense. Hence both prescribed open sign patterns have rational coefficient choices. All embeddings are nonzero.

Define rational symmetric d×d matrices on that basis:
J_±(i,j)=Tr_F/Q(a_± θ^{i+j}),
B_±(i,j)=−Tr_F/Q(a_± θ^{i+j+1}), 0≤i,j<d.
At any real scalar x, B_±+xJ_± is congruent via the real invertible Vandermonde matrix to diag_i(σ_i(a_±)(x−θ_i)). In particular J_± nonsingular and at x=θ each block PSD rank d−1, exactly one zero diagonal in congruence. Conversely both blocks PSD forces x≥θ from σ₀(a_+) and x≤θ from σ₀(a_-). Thus G0(x)=B0+xJ0 with B0=B_+⊕B_-, J0=J_+⊕J_- is PSD iff x=θ, of rank 2d−2 there. All other embeddings’ signs are chosen to make the remaining diagonal terms strictly positive at θ. No assumption that θ is largest or smallest conjugate.

## 2. Rational hyperbolization, preserving feasible parameter and rank

Put n=2d. Choose positive rational c>|θ| max_i Σ_j |J0_ij|, so cI−θJ0 is positive definite by the operator norm bound for a real symmetric matrix (or diagonal dominance). Form the 2n×2n rational pencil
G1(x)=diag(B0+xJ0,cI−xJ0).
At θ rank is (2d−2)+2d=4d−2, and PSD iff x=θ because the first block already forces it.

Use rational invertible
S=[[I_n,(1/2)J0^{-1}],[I_n,−(1/2)J0^{-1}]].
Direct multiplication gives S^T diag(J0,−J0) S=Jex=[[0,I_n],[I_n,0]]. Thus G2(x)=S^T G1(x)S=B+x Jex for rational symmetric B. It has the same PSD parameter and same rank. In coordinate order X_1,…,X_n,Y_1,…,Y_n the only variable entries are the n partner pairs X_i,Y_i, each affine with the identical parameter x and unit coefficient.

## 3. Literal mask ties the parameters without any external affine constraints

Adjoin 2(n−1) labeled auxiliary rows U_i=X_1+X_i and V_i=Y_1−Y_i for i=2,…,n. Let T be the rational (4n−2)×2n coefficient matrix consisting of identity followed by those row sums. Put H(x)=T G2(x) T^T. Specify exactly the rational constant (T B T^T)_{ij} whenever (T Jex T^T)_{ij}=0, including every diagonal. This is a literal partial Gram matrix: no constraint relates free positions in the input. Clear a positive rational denominator of TBT^T to obtain an integer version; scaling by positive integer preserves uniqueness, rank, field.

Any competing real PSD completion has real vector representatives. Its base submatrix agrees with B everywhere except the partners, so partner Xi,Yi value is B_Xi,Yi + z_i for independently unknown real z_i.

For auxiliary U_i, all Gram entries used by ||U_i−X_1−X_i||² are specified constants: these three coefficient rows lie in the X-side, pairwise Jex-orthogonal. In H(x) that difference is identically zero for every x. Thus the same quadratic form vanishes in every completion, forcing the actual vector relation. The analogous argument forces V_i=Y_1−Y_i. Now U_i·V_i is a specified rational value, since (e_1+e_i)^T I_n(e_1−e_i)=0. Expanding via the forced vector relations, its actual value is the B constant plus z_1−z_i; hence z_i=z_1 for every i. Therefore the base is the true pencil G2(z_1). Principal PSD forces z_1=θ by §1–2. The auxiliary vector relations then determine *every* unspecified entry of the entire Gram matrix from the base. Conversely H(θ) is an actual PSD completion. No residual free entry or variable identification assumption has been imposed outside literal observed positions.

The unique completion has rank4d−2 because T contains the identity, so multiplication by T and T^T preserves rank. Every entry belongs to F, and any base partner entry equals rational+θ, forcing field F exactly. Number of vertices 4n−2=8d−2. This is a nontrivial linear-order bound, though no minimality claim. In particular for arbitrary totally real degree d the algebraic degree of a *single* missing entry can be d, not just the compositum degree of many square roots.

## 4. Exact characterization for regular one-variable rational pencils (separate classical-linear-algebra bridge)

A real number θ is the singleton PSD parameter of a regular rational symmetric pencil B+xJ with J invertible iff θ is totally real algebraic.

Sufficiency §1 already constructs a regular pencil. Necessity: at the unique feasible point, G=B+θJ is singular (otherwise the open cone of positive definite matrices would contain an interval). det(B+xJ) is a nonzero rational polynomial (leading coefficient det J), so θ algebraic. Moreover all its roots are real: J^{-1}G has the same characteristic polynomial as G^{1/2} J^{-1} G^{1/2}, since these are products AB and BA with A=J^{-1}G^{1/2}, B=G^{1/2}; standard determinant identity gives equality. The latter is real symmetric. As det(B+xJ)=det J det(J^{-1}G+(x−θ)I), every complex root x is real. The minimal rational polynomial of θ divides the determinant, thus all conjugates θ real. Consequently the non-totally-real construction in the companion requires multiple affine variables (or a singular directional pencil); it does not contradict this exact regular-one-variable boundary. This is an algebraic characterization, not a claim about arbitrary partial Gram masks or all possible rank-constrained presentations.

## 5. Explicit exact non-Galois totally-real cubic

Take f(X)=X³−4X+1. It is irreducible over Q by rational root test, has three simple real roots in (−3,−2),(0,1),(1,2), and discriminant229 nonsquare, hence its cubic field is not Galois. Select θ middle root. Choose a_+=1−θ and a_-=-θ; their signatures on the increasing roots are (+,+,−) and (+,−,−). The multiplication-by-θ matrix on power basis is
M=[[0,0,−1],[1,0,4],[0,1,0]].
Trace matrices computed by tr(W M^{i+j}) and negative shifted trace with W=I−M or −M. Choose c=1+max_i Σ_j |J0_ij| (θ∈(0,1)); positive rational and sufficient. Matrix S and T above give explicit reproducible 22×22 partial integer Gram data by specifying exactly the zero directional-coefficient pairs, scale839056. Unique completion rank10 and field degree3. No need to print all 253 upper triangle positions; the replay constructs every entry and mask deterministically.

Exact replay /agent_notes/dec31-psd-completion-universality-replay.py verifies trace determinant pencils det J_± f(x) (simple root gives one-dimensional kernel), rational hyperbolization to Jex, every auxiliary relation support lies entirely in the actual known mask and has zero prescribed quadratic norm, exact tie equations z1−zi, 207 specified upper-triangle entries and scale839056. All proof steps universal, replay is not a numerical search.
