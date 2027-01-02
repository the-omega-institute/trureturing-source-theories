# Icosahedral coherence, exact projective rank four, and complete side-register quantum marginal rank law

## Scope and prior attribution

This extends the literal flag quantum rank theorem (actual full diagonal complement reduced matrices) in jan03-dag-flag-quantum-rank-proof.md and the protected literal face mask, with an exact additional block-quantum fibre classification. The tetrahedral oriented endpoint conflict graph is explicitly the regular icosahedral graph in golden-ratio coordinates, and its r-fold orthogonal rank is exactly 4r for every positive integer r. More generally all rank sizes p,q on the positive and negative tetrahedral flags have exact minimum joint orthogonal dimension max(4p,4q,3(p+q)). This supplies a full quantum side-register marginal theorem for arbitrary finite σ, even singular, including all coherences and arbitrary side entanglement: global minimum rank depends only its support rank, and the optimal diagonal block parameters are characterized exactly.

Classical snub tetrahedron / regular icosahedron relation is prior, not a new geometric discovery: see Coxeter-type snub operation in *Operations on Oriented Maps*, Symmetry 9 (2017) 274 §2.5 (doi:10.3390/sym9110274), and *Regular and Irregular Chiral Polyhedra from Coxeter Diagrams via Quaternions*, Symmetry 9 (2017) 148 §4 (doi:10.3390/sym9080148), explicitly realizing the regular icosahedron from the tetrahedral rotational subgroup and exact golden ratio. Our map preserves the actual ordered flag labels, and is an exact new link to literal quantum marginal rank rather than a claim to invent the icosahedron.

Credit Wocjan–Elphick, [arXiv:1806.02734v3](https://arxiv.org/html/1806.02734v3), Theorem3 and Remark1 for the general nonsingular weighted inertia lower bound on projective rank (and Cvetković classical inertial independence bound). Their §6 gives examples and criterion, but no icosahedron instance. Hogben–Palmowski–Roberson–Severini arXiv:1502.00016 provide standard projective rank/r-fold orthogonal representations. Bounded independent searches Jan2 for exact 'icosahedral graph projective rank', 'icosahedron inertia bound quantum chromatic', weighted icosa inertia, and primary Wocjan paper yielded no matching icosahedral projective rank certificate; no worldwide priority assertion from negative search. If graph value is independently known, the actual three-relation signed certificate, all p,q weighted dimension and quantum block fibre connection are still the distinct contribution. No public-open first-solve KPI or arbitrary graph projective rank claim.

## 1. Exact tetrahedral flag labels and golden-ratio graph

Use coherently oriented faces
 f0=(0,1,2), f1=(0,3,1), f2=(0,2,3), f3=(1,3,2).
Number positive flags h_0,...,h_11 by face order, then start vertex in listed order, where e is edge to the next vertex cyclically. Number negative flags h_12,...,h_23 similarly but e is edge to the previous vertex. Thus every flag is an actual triple (v,unordered edge e,unordered face f). Within a sign, distinct flags never share two labels (the compatible two-coordinate row has one flag of each sign). Distinct flags are adjacent in conflict graph when sharing any actual vertex, edge or face.

Set φ=(1+√5)/2, satisfying φ²=φ+1. The following exact 12-coordinate map is in positive flag number order:
 (0,−1,−φ), (−1,−φ,0), (−φ,0,−1),
 (φ,0,−1), (φ,0,1), (1,−φ,0),
 (0,1,−φ), (−1,φ,0), (1,φ,0),
 (0,−1,φ), (0,1,φ), (−φ,0,1).
These are precisely the twelve standard regular icosahedron vertices, a bijection. Every vertex norm²=φ+2; for distinct vertices p_i,p_j, exact dot product φ iff the actual flags share one label (check all 66 unordered pairs by φ²=φ+1; replay below). Hence distance²=4 exactly on the conflict edges and greater on other distinct pairs (other products −φ or −φ−2), no decimal arithmetic. This is the actual icosahedral skeleton. Vertex/edge/face adjacency contributions partition its 30 edges: each vertex has two mesh-vertex-sharing neighbors, one edge-sharing, two face-sharing. Odd tetrahedral vertex permutation reverses orientation and preserves all rank incidences, identifying negative graph as well.

## 2. Three-relation exact signed inertia certificate

Define W as a real symmetric 12×12 matrix with zero diagonal and, for distinct positive flags, W_ab=3 if sharing original vertex, −3 if sharing original edge, −2 if sharing original face, zero if none. Equivalently W=3 V−3 E−2 F with actual conflict adjacency matrices of each rank, not an arbitrary fit. Since no two distinct same-sign flags share multiple labels, these cases disjoint. In the numbering above its exact matrix is:
```
0 -2 -2 3 0 -3 3 0 0 0 0 0
-2 0 -2 0 0 3 0 0 0 3 0 -3
-2 -2 0 0 0 0 -3 3 0 0 0 3
3 0 0 0 -2 -2 3 0 -3 0 0 0
0 0 0 -2 0 -2 0 0 3 -3 3 0
-3 3 0 -2 -2 0 0 0 0 3 0 0
3 0 -3 3 0 0 0 -2 -2 0 0 0
0 0 3 0 0 0 -2 0 -2 0 -3 3
0 0 0 -3 3 0 -2 -2 0 0 3 0
0 3 0 0 -3 3 0 0 0 0 -2 -2
0 0 0 0 3 0 0 -3 3 -2 0 -2
0 -3 3 0 0 0 0 3 0 -2 -2 0
```
Its exact characteristic polynomial is (λ+1)(λ+4)^2 (λ³−3λ²−60λ−20)^3. The cubic signs at −10,−1,0,10 are −,+,−,+, so it has exactly two negative simple real roots and one positive simple real root. Thus inertia(3 positive,0 zero,9 negative). Independently, leading principal determinants sizes2 through12 are
 [−4,−16,36,64,−1040,7056,−10780,83006,−97020,112000,−128000].
The initial 2×2 [[0,−2],[−2,0]] has one positive and one negative eigenvalue. Block Schur complement symmetric congruence splits it off; every subsequent scalar elimination pivot is the ratio of consecutive leading minors and nonzero. Signs +,−,+,−,−,−,−,−,−,− give two positive and eight negative scalar pivots, confirming same inertia and invertibility. Both exact checks in standalone replay; no floating eigenvalue computation justifies this certificate.

For any family of complex linear subspaces U_a⊆C^D for positive flags with U_a⊥U_b on shared-label graph edges, dimensions d_a arbitrary nonnegative, consider S=⊕_a (e_a⊗U_a)⊆C^12⊗C^D. On S the Hermitian form W⊗I_D vanishes identically as sesquilinear form: diagonal W entries zero, every edge term annihilated by actual subspace orthogonality, all nonedge weights zero. The form has inertia (3D,9D), with no kernel. Projection of S onto its positive spectral subspace is injective; a vector in its kernel is purely negative and has zero quadratic form only if it vanishes. Thus
    Σ_a dim U_a ≤ 3D.
In particular for uniform rank p, D≥4p. Conversely proper 4-coloring in positive flag order
    (0,1,2, 1,3,2, 3,0,2, 0,1,3)
assigns disjoint p-dimensional coordinate subspaces to its colors in C^(4p), proving exact all-p optimal dimension, including complex representations. Real coordinate upper is exact too. This proves ξ^[p](Ico)=4p, ξ_f(Ico)=4. For unequal ranks the same inequality yields projective packing number at most3 and the independent triple of graph attains3 (replay). This is the nonsingular weighted inertial general method credited above, with exact rank-relation weights and physically derived graph. Neither minimal ordinary graph rank unrelated to graph zeros nor all graphs are claimed.

## 3. Exact mixed orientation dimension law

Now use full 24-flag conflict graph. Require a subspace U_h of dimension p on every positive flag and q on every negative flag, with actual shared-label orthogonality, p,q any nonnegative integers not both zero. Lower bounds:
- positive and negative induced graphs are icosahedral, giving D≥4p and D≥4q by §2.
- all six flags in any one face are pairwise conflicting (share actual face), three each sign, giving D≥3(p+q).
Thus D≥max(4p,4q,3(p+q)). To prove matching upper, an ordinary multicoloring is sufficient: give each flag its specified number of distinct color coordinates, with shared-label flags having disjoint sets; corresponding coordinate subspaces then exact.

Primitive (1,1) coloring: full flags ordered per face by vertex with the outgoing flag first and incoming second, palettes
 f0=(0,1,2,3,4,5), f1=(4,2,3,0,1,5), f2=(3,5,1,0,2,4), f3=(0,4,5,1,3,2).
These use six colors. Direct actual flag comparison verifies all shared labels differ in color.

Primitive (1,2) multicoloring: in numbering h0..h23 of §1, use nine colors whose four-flag independent sets are
    (0,4,19,21), (2,15,20,21), (5,14,18,22),
    (10,14,17,18), (7,9,12,16), (1,8,15,23),
    (11,12,17,20), (3,13,19,22), (6,13,16,23).
Each independent set contains mutually disjoint actual vertices, edges and faces; each positive flag occurs once, each negative flag twice. Exact replay checks all. Hence dimension9.

Primitive (1,3) multicoloring: take the independent set (0,16,19,21) (one positive, three negatives) and its images under all 12 even permutations of original tetrahedral vertices, allowing distinct colors even if an image set repeated. Each image preserves orientation and is independent. Even permutations act transitively on each orientation's twelve flags, since fixing a flag fixes its vertex, the other edge endpoint, the third face vertex, and the remaining vertex, hence action free and both sign sets size12. Thus among 12 image colors, each positive flag occurs once and each negative flag thrice. This gives dimension12. An odd permutation reverses orientation, producing (2,1) and (3,1) versions. Endpoint (1,0),(0,1) use four colors by §2.

For p≥q>0 and p≤3q, express p−q in [0,2q] as sum of q numbers in {0,1,2}. Direct-sum q primitive groups of dimensions 3(1+a+1), with multiplicities (1+a,1), a∈{0,1,2}; total (p,q) and dimension3(p+q). If p≥3q, take q copies of (3,1) and p−3q copies of (1,0), dimension12q+4(p−3q)=4p. Includes q=0. Swap signs for p<q. All used colors represented by nonempty independent sets. This proves exact weighted dimension
    D_min(p,q) = max(4p,4q,3(p+q)).
Not merely rank-one coloring nor a fractional limit: arbitrary p,q integral, complex noncommutative subspace lower, exact real coordinate upper.

## 4. Full quantum block marginal fibre with arbitrary side register

Let σ be any finite-dimensional density matrix on Q, including singular, with s=rankσ≥1. The target for each pair VE,VF,EF together with Q is diag(b)⊗σ, where b has value 1/12 on every compatible original tetra pair row, zero elsewhere (there are twelve such rows for each deleted register). This is an actual specified full reduced density matrix, not only a trace/probability law, and σ itself may be non-diagonal. The global variable is arbitrary PSD trace-one ρ on C^V⊗C^E⊗C^F⊗Q, with those three full pair-Q matrices.

By tracing Q, the actual scalar pair diagonals have zero invalid rows. Every nonflag full tuple has zero total diagonal block trace, because the earlier literal support theorem applies. A positive Hermitian diagonal block of trace zero is zero; then PSD 2×2 minor constraints force every row/column of that block to vanish. Equivalently the full matrix supports the actual flag span tensor Q. Similarly the Q marginal σ forces support inside suppσ (or from all diagonal flags as follows), so singular matrices cause no extra freedom. Define (B_h) as the Q-by-Q principal block for flag h. Every compatible pair row has exactly two opposite-sign flags, and its Q diagonal block in partial trace is their sum
    B_h+B_k=σ/12 := T.
The connected flag adjacency graph with such opposite sign pairs propagates B_h=A on all positive flags and B_h=T−A on all negative flags, for a single Hermitian 0≤A≤T. Both directions follow by linear propagation from a root; no commutation of A and T is assumed. Both blocks vanish on kerT by positivity, and 12 Tr A+12 Tr(T−A)=Trσ=1.

For distinct flags h,k sharing any label, choose shared rank adjacent to a differing rank from the earlier theorem: the complement pair reduced off-diagonal **Q matrix block** has only one possible flag completion. Every other term vanishes by support. Its prescribed value is zero as an entire Q matrix because marginal target is diagonal in pair labels. Hence ρ_hk=0 (all Q indices, not only traces). Conversely if these shared offdiagonal blocks are zero and diagonal blocks are A/T−A, the full three pair-Q matrices are exactly target by the same actual partial-trace formula; no independence or product requirement on global ρ. Block coherences between disjoint flags can be arbitrary subject to PSD.

Fix any 0≤A≤T. Set p=rank A, q=rank(T−A). Factor ρ as Gram of block maps B'_h:Q→C^D, D=rankρ, with diagonal B'_h*B'_h equal A or T−A. Thus range(B'_h) has dim p or q, and shared-label vanishing gives orthogonality of these ranges, regardless of noncommuting A and T. By §3, D≥max(4p,4q,3(p+q)). Conversely use exact coordinate subspace multicoloring from §3 with dimensions p,q. Choose full-row Gram root L_+:Q→C^p with L_+*L_+=A (spectral factor), similarly L_- for T−A; even when p or q is zero use zero-dimensional factor. For each positive or negative flag embed the corresponding C^p/C^q isometrically into its color subspace in C^D, composing L_+/L_- to get block map. Their joint Gram is PSD, trace1, has required diagonal blocks and shared offdiagonal zeros. It therefore satisfies actual marginals, and rank≤D; lower proves equality. Thus at **every fixed matrix-valued diagonal parameter A** the exact minimum global rank is
    R_min(A;σ)=max(4 rank A,4 rank(T−A),3(rank A+rank(T−A))).
Full global purification ancillary minimum is same rank by Schmidt/spectral construction. Cleanly separates endpoint memory demand from mixed-support operator freedom; no extra block diagonal constraints beyond the actual fibre parameter choice.

Unconstrained over A: p+q≥s, since A+(T−A)=T and each supported in suppσ. For s=1, A=αT with α∈[0,1]; endpoint p,q=(1,0)/(0,1) gives rank4 and nontrivial interior both1 gives6, hence opt4. For s≥2 choose A supported on spectral subset of T of rank floor(s/2), leaving rank ceil(s/2) for other block. These p,q obey 4max(p,q)≤3s (also the s=3 case uses the primitive nine-color chart). Thus exact global minimum 3s; lower mandatory face clique. For σ=I_r/r the construction is rational, choosing A=(1/(12r)) times a coordinate projection and B'_h columns sqrt(c) times color basis vectors; full Gram entries 0 or c, rank3r.

Moreover at s≥2, precisely the diagonal parameters A capable of minimum rank3s are those with p+q=s and p,q≤3s/4. On suppT normalize C=T^(-1/2) A T^(-1/2), so 0≤C≤I; ranks preserved by invertible congruence. Then p+q=s + number of eigenvalues of C strictly between 0 and1, counted with multiplicity. Hence p+q=s iff C is an orthogonal projection. This is a characterization of rank-minimizing **block parameters**, not of every rank-minimizing global Gram matrix. It remains valid when σ and A do not commute (normalization by T), and for singular σ use restriction to support. Endpoint A=0/T requires exactly4s; allowing genuine operator split makes 3s attainable for s≥2, an exact quantum-side rank advantage despite the same classical pair table.

As contrast, for suspension sphere of m≥3 with actual 6F flags and pair-Q target b=2/(6F), all same block propagation works with T=σ/(3F), and exact positive/negative Δ=max(m,4) coloring from preceding theorem. At any vertex of mesh degree Δ there are Δ flags of each orientation, all mutually conflicting, so lower D≥Δ(p+q). Independent orientation color palettes with repeated multiplicity give upper equality. Thus suspension fixed block parameter minimum Δ(p+q), global minimum Δs, endpoint also Δs. The tetrahedral excess (icosahedral frustration in one sign) distinguishes two actual sphere triangulation families in quantum marginal completion; same topology S², different coherent rank geometry.

## 5. Exact verification and scope

Standalone replay constructs actual flag tensor indices and all pair-Q reduced matrix entries (including Q offdiagonals and all disjoint-flag coherences), verifies symbolic golden ratio graph adjacencies, 12×12 literal W support, characteristic polynomial and Schur pivots, all primitive multicolor charts and many mixed rank choices, and rational PSD Gram constructions for maximally mixed and noncommuting block parameter examples. Analytic proof handles all dimensions and arbitrary Hermitian A, σ. Prior generic inertial/projective-rank and snub geometry credited; no claim of a globally novel Platonic solid, full quantum marginal problem, or public-open problem first resolution.

Untouched exact standalone replay EXIT0: 66 symbolic golden-ratio dot-product comparisons, 30 actual weighted graph edges, independent characteristic polynomial and rational Schur inertia (3,0,9), exact projective packing certificate and independence/clique number3, 255 mixed multicolor choices p,q≤15 with 12,060 coordinate slots, 86 literal full block-Gram density panels with 32,156 nonzero entries including 24,092 coherences, five noncommuting block controls and two singular side density controls, parameter/rank optimum arithmetic for side support rank1..50. Every actual pair-Q matrix target checked including Q offdiagonal entries. PASS.
