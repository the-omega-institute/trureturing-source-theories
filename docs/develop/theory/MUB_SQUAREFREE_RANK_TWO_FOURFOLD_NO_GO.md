# Rank-two fourfold unbiased measurements are impossible at every squarefree nonbinary outcome number

## Theorems and exact scope

**Theorem A (axis-sharing obstruction).** In the actual common real-mode chart of any rank-two quaternionic 4-UM, distinct triad groups cannot share any corresponding labeled axis line. This is valid at every n≥2. Thus all triad groups are isolated in every one of the three real multiplication tensors. For each group of m_G modes, each of the three contrast bases yields a uniform partition of the n outcomes into h_G=m_G+1 cells. These group partitions are pairwise independent within each basis, and their centered subspaces exhaust 1^⊥. Consequently any actual rank-two 4-UM must satisfy the integer conditions

    each h_G≥2,    h_G | n,
    h_G h_H | n for distinct groups G,H,
    Σ_G(h_G−1)=n−1.                              (A)

**Theorem B (unconditional squarefree exclusion).** For every squarefree integer n>2, there is no algebraic 4-UM of positive common complex rank two with n outcomes (equivalently on C^{2n}). This includes all odd prime outcomes and all squarefree composite outcomes, not only n=5,6,7. By heredity the same rank-two exclusion holds for every k-UM with k≥4 at these outcome numbers, and protected algebraic/spectral equivalence transfers it to spectral k-UM. This is a full all-squarefree rank-two result; it makes no claim about larger even ranks, nonsquarefree n (such as n=8,9,12), ordinary complex rank-one MUBs/Zauner, or the unrestricted nonbinary 4-UM existence problem. It subsumes the earlier specific n5,6,7 rank-two exclusions conceptually, and should not count those parameters again as independent public problems.

**Prior and exact dependencies.** Designolle–Farkas [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1), §VI, leaves genuinely higher-order n>2 existence open. Rupawalla's [Nov6 four-outcome all-rank nonexistence report](https://www.danielrupawalla.com/research/fourfold-unbiased-measurements/v2/paper.pdf) concerns n=4, outside the squarefree n>2 theorem. Protected #2047 gives simultaneous quaternionic coordinates of actual rank-two 4-UMs for all n; #2157 gives the rank-two quaternionic gauge from three-setting determinant balance when n≥5. The actual anchored common real SVD, literal quaternionic fourth dot condition, real tensor equation, repeated relative-rotation determinant and geometry of axis sharing are proved in the n5 rank-two no-go source [PR #2165](https://github.com/the-omega-institute/trureturing-source-theories/pull/2165), now merged, docs/develop/theory/MUB_N5_RANK_TWO_FOURFOLD_NO_GO.md blob e178dc36c3f3c10d8b68c0390cd2d8a0eedaadab, companion #4795. The n6/n7 dossiers (exact separate proof SHAs 908b453843c0e99abffe2182bb8f01889f5cf1924aded39e8abc2e9df308fec9 and 046a0a50480ab89f51c224e004ad65f0071fe48f6d6f4100e466a9f372a6d743) already prove uniform partition trace and disjoint-square support product bounds; here we use those arguments explicitly. The new single-edge tensor identity dramatically strengthens the earlier two-edge path restriction and produces the all-squarefree theorem without finite graph enumeration. Bounded protected and primary public searches for squarefree rank-two higher-unbiased nonexistence, shared-axis quaternionic fourfold obstructions and modal partitions found no matching result. This is a scoped structural exclusion, not a claim to have exhausted all prior work or solved the authors' unrestricted open problem.

## 1. Actual common-mode chart and the literal tensor equation

An actual complex rank-two 4-UM has, by the protected gauge, four quaternionic rank-one bases in H^n. Choose one anchor ray A0 and right-gauge each ray of the other three bases B,C,D so its overlap with A0 is the positive real 1/√n. The actual transition matrices are quaternionic unitary and have constant real entry 1/n by the incident triple identities. Set T_BC=J/n+X, T_CD=J/n+Z, T_BD=J/n+Y (J the all-ones matrix). Then X,Z,Y are pure imaginary quaternionic matrices, centered, with XX*=X*X=ZZ*=Z*Z=YY*=Y*Y=P=I−J/n and XZ=Y. Every centered physical entry has squared norm (n−1)/n². The common real-mode theorem of #2165 §§1–3 supplies *common* real n×m contrast orthonormal matrices U,V,W, m=n−1, and signed unit imaginary axes a_i,c_i perpendicular, b_i=a_i c_i=a_i×c_i, such that

    X=U diag(a_i)V^T, Z=V diag(c_i)W^T, Y=U diag(b_i)W^T.

This theorem is genuine simultaneous SVD of the three actual pair maps on the contrast space, not an independent gauge for each physical triangle. It uses real component simultaneous SVD and the commuting middle axis projections. For a physical outcome triple j,k,l, let x=X_jk, z=Z_kl, y=Y_jl. The literal fourth reversed-cycle pairs through A0 give the real dot identity x·y+z·y−x·z=0. Define symmetric centered multiplication tensors, e.g. U_{pqr}=Σ_j U_jp U_jq U_jr, and similarly V,W. Orthogonal projection of the physical dot identity into the three mode bases gives for every ordered p,q,r

    (a_q·b_r) U_{pqr} − (a_p·c_r) V_{pqr} + (b_p·c_q) W_{pqr}=0.     (1)

Thus all six permutations use the same real triple of scalar tensor coefficients by symmetry. Also Σ_i T_{pii}=0 for each T, because each contrast row has squared norm (n−1)/n and columns are centered.

Triad groups consist of modes with the same three **corresponding unoriented labeled axis lines** (a,b,c). Two distinct groups can share at most one corresponding line, since sharing two determines all three orthonormal lines. Mode-column signs are independent as follows: flipping signs in U,V,W changes the signs of a,b,c by ε_Uε_V,ε_Uε_W,ε_Vε_W and preserves b=a×c. Therefore axes can be sign-aligned within any triad group and a common real orthogonal rotation of the three mode bases within the group leaves their actual centered pair matrices unchanged. This is used in repeated-coefficient polarization and does not mix physical outcomes.

The n5 repeated determinant lemma shows: if distinct groups share no line, all three repeated coefficients T_{ppr} vanish across them; if they share color a,b,c respectively, their corresponding forbidden tensor W,V,U has both repeated directions zero. Proof: the repeated coefficient determinant is 16(w²x²y²+w²x²z²+w²y²z²+x²y²z²) in relative unit quaternion coordinates, positive unless a coordinate line is shared. With exactly one shared line the off-diagonal entries in the other two axes force the specified forbidden coefficient zero. Via common within-group rotations, polarization gives the same vanishing when the repeated-mode pair is any two modes in that group.

## 2. New single-edge tensor identity: no third-mode restrictions

Let p,q be any modes in distinct triad groups sharing their a axis line (the other colors follow by relabeling B,C,D). Align a_p=a_q, and take a common proper rotation so the p frame (a_p,b_p,c_p)=(e1,e2,−e3). Then the q frame differs by a rotation about e1; write its cosine A and sine B. The groups are distinct, so B≠0 (otherwise both other lines also coincide). Explicitly

    a_p=a_q=e1,
    b_p=e2,    b_q=(0,A,B),
    c_p=−e3,   c_q=(0,B,−A).

The third mode r may be arbitrary, including arbitrary relative axes and any third group. Apply (1) to (p,q,r) and (q,p,r). Since a_p=a_q, their U and V terms are **identical** (all tensor entries symmetric), while their W coefficients are b_p·c_q=B and b_q·c_p=−B. Subtract the equations:

    2B W_{pqr}=0.

Hence W_{pqr}=0 for every r. This does not require r to share a line with either group, a two-edge path, or any separation from singular angles. The same result holds for any pair of modes in the two groups: sign changes multiply coefficients by signs only, preserving vanishing. Swapping the physical settings B,C maps oriented imaginary pair axes (x,y,z) to (−x,z,y) and swaps U,V; swapping C,D maps them to (y,x,−z) and swaps V,W. Both preserve the fourth dot relation; these swaps generate all color permutations with compatible signs. Thus the identity reads in all colors: for two distinct groups sharing one axis, **all** tensor coefficients in the corresponding forbidden tensor involving a mode from each group vanish, with no condition on the third mode. This is strictly stronger than the earlier two-color path lemma.

For clarity the six coefficient rows when the third frame r has real proper rotation matrix R relative to p (ordered left-handed triad represented as columns (a,b,−c)) are

    [R_01, R_02, B]
    [A R_10+B R_20, 0, −R_12]
    [R_01, R_02, −B]
    [R_10, 0, −A R_12−B R_22]
    [0, A R_20−B R_10, −R_21]
    [0, R_20, −A R_21+B R_11].

Only the first and third rows (from the two permutations above) are needed. Even if r=p or q the repeated restriction gives the same vanishing; the direct subtraction itself also holds after substituting that relative frame. The replay checks the literal rows symbolically and independently on exact quaternionic rotations.

## 3. Shared axis contradicts disjoint-square product norm

For a fixed tensor T (one of U,V,W), let S_G be the real span of its contrast columns in a triad group G. These are mutually orthogonal centered subspaces. Define Q(G) to contain G and every other group sharing an axis color that is *not* forbidden for tensor T. By the repeated-mode vanishing and group rotation polarization, for any real outcome function v∈S_G, its entrywise square v² has contrast components only in groups Q(G), plus its constant component ||v||²/n. This statement holds for all v in the group, not just one basis column: rotate its normalized direction into a real column inside the sign-aligned group and use the unchanged actual modal chart.

Suppose distinct groups G,H share a. Choose tensor T=W, whose forbidden color is a. Then H∉Q(G) and G∉Q(H). Moreover Q(G)∩Q(H)=∅. If another group L belonged to both, it would share an allowed (b or c) corresponding axis line with each of G,H. This would make an axis-sharing triangle with one edge a and two edges in {b,c}; impossible. Indeed if two edges have the same color, transitivity forces the third same, and a rainbow triangle is impossible by the orthogonal-axis geometry: if G,H share a, H,L share b, L,G share c, then H's b line is perpendicular to both G's a and G's c lines, hence equals G's b line, forcing G,H to share two and be the same group. This geometry requires distinct groups but no other genericity.

For nonzero v∈S_G,w∈S_H, their squared outcome functions have disjoint centered supports as above. Taking the real inner product of their squares therefore gives

    ||v w||² = <v²,w²> = ||v||² ||w||²/n >0,          (2)

where v w is ordinary entrywise product. On the other hand, §2 shows every tensor entry involving one column from G and one from H has zero coefficient in T for every mode index r, and their constant product coefficient is zero by orthogonality of S_G,S_H. By linear expansion of v,w, the product v w has no coefficient at all in the orthogonal basis of R^n consisting of normalized constant and all contrast columns; hence it is exactly zero. This contradicts (2). The other shared colors are identical after the physical relabeling already justified. Therefore no two distinct triad groups share even one corresponding axis line. This establishes Theorem A's first assertion for arbitrary n.

## 4. Uniform independent partitions and squarefree arithmetic

Since there are no axis-sharing edges, every triad group is isolated for every one of the three tensors. For a group G, repeated cross coefficients vanish in both directions with all outside groups. By sign-aligned common group rotation and polarization, the real span S_G plus constants is a unital algebra under pointwise multiplication. Such an algebra is exactly the functions constant on a partition of the coordinate set: define position equivalence classes from all its functions, choose a generic linear combination separating the finite classes, then use real polynomial interpolation to get their indicators. The number of cells is h_G=1+dim S_G.

The partition is uniform. For each v∈S_G, pointwise multiplication by v is a selfadjoint real diagonal operator preserving that algebra and its orthogonal complement. In the latter's basis of outside contrast columns, every diagonal multiplication coefficient Σ_j v(j)t_i(j)²=0 by the repeated restrictions from outside i into G. Thus its trace there is zero. If cell sizes are n_1,...,n_h and v's values v_i have weighted mean zero, this complement is the direct sum of within-cell contrasts, and its multiplication trace is Σ_i(n_i−1)v_i=−Σ_i v_i. Vanishing for every weighted-zero-mean v forces all n_i equal. Hence h_G divides n.

For two different groups their centered spaces are orthogonal. The centered indicators of a cell of each associated partition have zero inner product, so every such pair of cells intersects in exactly n/(h_G h_H) positions; integrality gives h_G h_H | n. Finally the groups partition the complete set of n−1 orthonormal contrast modes, giving Σ_G(h_G−1)=n−1. These prove the arithmetic necessary conditions (A). Their derivation is exact for each of U,V,W; only one basis is needed for the arithmetic conclusion.

A one-group actual chart is impossible whenever n>2. Then all a_i parallel and each centered X entry has norm √(n−1)/n, so it is ±√(n−1)/n times one fixed unit imaginary axis after signs. The off-diagonal real row product in XX*=P would require the integer dot product of row signs to equal −n/(n−1), impossible for n>2. Thus there must be at least two triad groups.

Suppose now n is squarefree. Since h_G h_H divides n for every distinct pair, the h_G are pairwise coprime (otherwise a common prime factor would occur squared in n). Each divides n, so their product divides n. But with at least two factors all h_G≥2,

    ∏_G h_G = ∏_G (1+(h_G−1)) > 1+Σ_G(h_G−1)=n,

because at least one positive cross term occurs. This contradicts divisibility by n. Therefore no such chart exists, and no actual rank-two fourfold measurements exist at any squarefree n>2. This argument includes nonprime squarefree outcomes directly; no finite graph enumeration or numerical approximation is needed. For nonsquarefree n the arithmetic conditions can be feasible (e.g. real Hadamard sign partitions when n is divisible by four), so the proof does not assert all nonbinary n.
