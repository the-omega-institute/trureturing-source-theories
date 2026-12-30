# Exclusion of the all-dependent boundary by actual common-reflection Gram geometry and face-scale coherence

Combines the actual bounded-minimum properness theorem, the prior complete complex-triple separation (#1864), the actual all-three nonpure constant-profile obstruction, the anchor-invariant discriminant and shared-label collinearity (#1639 and MacGregor), and a new exact common-row-swap quaternionic Gram calculation. The remaining possible unbounded regime (all four anchor shapes diverge together) is impossible. Consequently the full actual all-independent quaternionic MU quartet locus in H³, if nonempty, has a finite universal bound on all four intrinsic anchor shapes, is compact in normalized ray-family space, and has uniform positive face discriminants and pairwise shape gaps. No numerical universal shape bound, all-independent quartet existence, or unrestricted complex MUB6 conclusion is asserted.

## 1. All-dependent possible limits give an actual common row-transposition involution

Assume a sequence of actual all-independent quaternionic MU quartets with unbounded largest shape. By bounded-minimum properness, after subsequence all four intrinsic shape constants tend to infinity. The variance of three squared masses in [0,1] is bounded, so the actual intrinsic face scales h=v_i/C_i tend to zero on all four faces. Thus any compact normalized ray-family limit is an actual quaternionic MU quartet with all four faces dependent, i.e. repeated first-component profiles at every anchor by the established anchor-invariant discriminant. By #1864 it has no complex triple. In particular no constant first-component profile in any relative Fourier chart can be pure (identically 0 or 1), since a pure row exhibits a shared complex triple.

Fix one limit basis as coordinate anchor. At that anchor the other three bases have literal phase vectors p^u (u=1,2,3) and Fourier frame F. The three relative Hopf-dot profile columns are pairwise centered-collinear by MacGregor's shared-label area identity (all three edges share labels), including dependent columns. Every column repeats a row pair. If all columns are constant, every pair repeats; otherwise choose a nonconstant column, whose repeated pair is unique, then collinearity forces that same repeated pair in every other nonconstant column, with constant columns automatic.

For that row pair r,s, MacGregor's repeated-entry criterion gives that the three equilateral unit-quaternion vertex sets T_rs(p^u)={p^u_r ω^k conj(p^u_s):k∈F3} intersect pairwise. Three such equilateral triples with pairwise inner products −1/2 necessarily have a common vertex: choose one point in each pairwise intersection; if two coincide it is common; otherwise three chosen points have pairwise inner products −1/2 and hence sum zero, so each is the third point of the triangle containing the other two and is common to all. This is the three-label part of the primary Lemma4 proof, not its four-label paw exclusion.

Let z be a common vertex. Shift Fourier column labels separately by characters so p^u_r conj(p^u_s)=z for all u, using invertibility of r−s mod3. A common diagonal left unitary sends z to 1; then p^u_r=p^u_s for each of the three other bases. Permute the coordinate rows to make r,s=1,2. Every permutation of F3 is affine, so its row action on F is a column permutation and right column phases. The common row transposition S now commutes with every repeated-row diagonal and preserves the rays of F, hence all four bases. Each basis has exactly one fixed plus ray (coordinate e0 or Fourier index0), and one transposed pair of rays of the form (g_i±m)/√2, where m is a common unit vector in the one-dimensional quaternionic minus eigenspace of S and g_i is a unit vector in the two-dimensional quaternionic plus space. To arrange the common m phase, right multiply both members of each transposed pair by its common minus coefficient inverse. The fixed plus ray is orthogonal to g_i in the plus space. Signs of g_i from choosing a pair order are harmless.

## 2. Four plus complement vectors and the common reflection plane

For each distinct pair of bases i,j the two-by-two MU conditions on their transposed ray pairs imply |<g_i,g_j>±1|²/4=1/3. Subtraction and addition show <g_i,g_j> is purely imaginary and has squared norm 1/3. The 4×4 quaternionic Gram G of the four actual g_i has diagonal one, trace4 and trace(G²)=4+12/3=8. Its rank is at most two since the plus space is H², and its nonzero eigenvalues are nonnegative real. Equality in the two-eigenvalue trace square bound forces exactly 2,2, so G²=2G. Put K=G−I. It is quaternionic Hermitian, has zero diagonal, pure imaginary off-diagonals, and K²=I.

Write K=iM_1+jM_2+kM_3 with real skew-symmetric 4×4 matrices M_a. Comparing imaginary quaternion coefficients in K²=I gives [M_1,M_2]=[M_2,M_3]=[M_3,M_1]=0, and the real part gives −Σ M_a²=I. Commuting real skew matrices simultaneously decompose into common orthogonal real two-planes of rotation (simultaneous diagonalization of commuting complex skew-Hermitian matrices, paired under complex conjugation). There is no common real kernel since −Σ M_a²=I. In real dimension four there are two orthogonal planes with skew unit rotation operators J_1,J_2, acting as zero on the other plane. Thus K=u J_1+v J_2 with u,v unit imaginary quaternions, by squaring separately on each plane.

Choose signs of the plane rotations so the Hodge star on skew coefficient two-forms (in the original oriented label space 0,1,2,3) exchanges J_1,J_2; changing one sign correspondingly changes the respective quaternion coefficient. Then L=J_1+J_2 is self-dual, R=J_1−J_2 anti-self-dual, and K=m_0 L+n_0 R with m_0=(u+v)/2, n_0=(u−v)/2 perpendicular real imaginary vectors. In particular every imaginary off-diagonal lies in one common real plane P (extend a line arbitrarily if one coefficient vanishes). Reflection in P fixing m_0 and negating n_0, with an arbitrary perpendicular extension in the zero case, will be denoted T. The self-dual and anti-self-dual complementary coefficient equalities imply for complementary label edges ij,kl that K_ij=±T K_kl, with orientation signs absorbed into ±.

Let the three unit vectors √3 K_01, √3 K_02, √3 K_03 have angles a,b,c modulo π in an orthonormal coordinate system of P whose first axis is the fixed line of T. Then the six unoriented imaginary edge directions are
         01:a, 02:b, 03:c, 23:−a, 13:−b, 12:−c.           (1)
All angles are taken modulo π since only sign-independent widths are needed. This includes the collinear degeneracies.

## 3. Actual exceptional profile width in terms of K edge directions

First use label0 as coordinate anchor with its transposed coordinate pair in rows1,2, and g_0=(0,1) in plus coordinates (e0,(e1+e2)/√2). For each other basis u, choose its actual diagonal Fourier representation with p_1^u=p_2^u. The fixed Fourier ray is (p_0^u,√2 p_1^u)/√3 in plus coordinates. Before the minus gauge, the plus complement is (√2 p_0^u,−p_1^u)/√3 and the minus coefficient is p_1^u i. Right multiplying the transposed pair by −i conj(p_1^u) therefore gives
 g_u=(-√(2/3) p_0^u i conj(p_1^u), (p_1^u i conj(p_1^u))/√3).
Write v_u=K_0u=(g_u)_2, and z_u=p_0^u i conj(p_1^u). Then the repeated-row Hopf vector is ν(p_1^u)=√3 v_u and exceptional-row Hopf vector is ν(p_0^u)=z_u ν(p_1^u) conj(z_u)=(3√3/2)(g_u)_1 v_u conj((g_u)_1).

For distinct u,v external to anchor0, put A=√3 v_u, B=√3 v_v, C=√3 K_uv, all real unit imaginary quaternion vectors. Write x=A·B, y=A·C, z=B·C. Since conj((g_u)_1)(g_v)_1=K_uv+v_u v_v (the second-coordinate contribution is conj(v_u)v_v=−v_u v_v), its reversed quaternion expression is −K_uv+v_v v_u. Cyclicity of quaternion real part therefore gives the exceptional Hopf dot as
 −(27/4) Re[v_u(K_uv+v_u v_v)v_v(−K_uv+v_v v_u)].
Expand using A²=B²=C²=−1. The four terms' real parts are −Re(A C B C)/9, 0, 0, and −x/27. The zero terms are pure imaginary; the ordinary imaginary-quaternion dot/cross identity gives Re(A C B C)=2yz−x. Thus the exceptional dot is (3/2)yz−x/2. The repeated-row dot is x. Their difference is
          Δ_dot = (3/2)(yz−x).                           (2)
In the common plane P, yz−x=−sin(θ_A−θ_C) sin(θ_B−θ_C). The actual first-component squared mass is (1+Hopf dot)/2. With two repeated entries and one exceptional, its centered variance is (2/3)(Δ_dot/2)^2. Therefore the actual face variance at this anchor is
       (3/8) sin²(θ_A−θ_C) sin²(θ_B−θ_C).               (3)

The same formula holds with any of the four anchors in place of 0 and the corresponding K edge directions. To see that no independent orientation or gauge is introduced: send the anchor's fixed plus ray and g_i to the first and second plus coordinate vectors by a quaternionic unitary on the plus plane, preserve the common minus direction, and hence send its two transposed rays to coordinate lines. Every other basis's fixed Fourier index0 ray has equal repeated row components, so dephasing its order-three quaternionic Hadamard matrix with this fixed ray as first column gives a repeated-row diagonal times the standard F (the choice of conjugating the primitive root changes the common right quaternion phase of all three phase entries and preserves the repeated-row equality). Choose one external F as reference by common repeated-row diagonal left gauge. Restoring the common minus phase merely conjugates all K entries by a common quaternion; independently exchanging pair members changes edge signs. Thus the dot formula and its absolute trigonometric widths computed from the same original K remain valid at every anchor.

## 4. Four-face actual limiting variance table

Put S_ab=sin(a+b), D_ab=sin(a−b), with the analogous S_ac,S_bc,D_ac,D_bc. Equations (1) and (3) give the following exact table of square-root variance, in units of √(3/8); each entry is an absolute value, and omitted anchors are not part of that face:

| Face | anchor0 | anchor1 | anchor2 | anchor3 |
|---|---|---|---|---|
|012| abs(S_ac S_bc) | abs(D_ab S_bc) | abs(D_ab S_ac) | |
|013| abs(S_ab S_bc) | abs(D_ac S_bc) | | abs(D_ac S_ab) |
|023| abs(S_ab S_ac) | | abs(D_bc S_ac) | abs(D_bc S_ab) |
|123| | abs(D_ab D_ac) | abs(D_ab D_bc) | abs(D_ac D_bc) |

Equivalently the formulas are each the product of the two sine differences of incident edge directions from the opposite edge direction, as in (3). The exact replay derives this table directly from the six assigned directions and verifies the polynomial cross-relations below.

Every sequence member before the limit has face variance v_i(F)=C_i h_F by actual normalized shape closure. Thus for two faces F,F' containing the same two anchors i,j, the cross-multiplied identity v_i(F) v_j(F')=v_i(F') v_j(F) holds. It passes to the limit by continuity, without assuming any limiting positive variance or bounded ratio. Substituting the table for the three choices of shared anchors 0,1;0,2;0,3 yields respectively
 S_bc^4 (S_ac² D_ac² − S_ab² D_ab²)=0,
 S_ac^4 (S_bc² D_bc² − S_ab² D_ab²)=0,
 S_ab^4 (S_bc² D_bc² − S_ac² D_ac²)=0.                  (4)

## 5. Exhaustion by the number of nonzero S terms

At every anchor the three relative first-component profiles cannot all be constant: they would either include a pure profile, hence a forbidden complex triple limit by #1864, or be all nonpure, excluded by our earlier exact all-three constant-profile lemma. Thus the first row of anchors in the table requires at least two of S_ab,S_ac,S_bc nonzero.

If exactly two are nonzero, relabel the three external labels so S_ab=0 but S_ac,S_bc nonzero. The first two equations in (4) force D_ac=D_bc=0. Hence a=c and b=c modulo π, so a,b,c all coincide modulo π. This makes the absolute values of S_ab,S_ac,S_bc the same, contradiction.

If all three S terms are nonzero, (4) forces equality of the three quantities S_ab² D_ab²,S_ac² D_ac²,S_bc² D_bc². But sin(a+b) sin(a−b)=sin² a−sin² b, and similarly for the other pairs. Therefore the three real numbers sin² a,sin² b,sin² c have equal pairwise absolute differences. Three points on the real line cannot have equal positive pairwise distances (the diameter would be the sum of the two consecutive gaps), so all three squared differences vanish. As all S nonzero, D_ab=D_ac=D_bc=0. The table then gives all three variances at anchor1 zero, a forbidden all-constant anchor. This is also a contradiction. Cases with fewer than two S terms already contradict the all-constant anchor condition. Thus the hypothetical all-dependent limit respecting actual shape coherence does not exist.

This excludes the sole possible unbounded regime from bounded-minimum properness, proving a global finite upper bound on all intrinsic shapes of the actual all-independent quaternionic MU quartet locus. The earlier bounded-minimum compactness theorem now applies to the full locus. Its face scales are uniformly positive and pairwise shape gaps uniformly separated; it forms a compact normalized ray-family subset if nonempty. The proof does not assert that this subset is nonempty or empty, nor settle unrestricted complex MUB6. It is a genuinely global exclusion of every dependent boundary accumulation (all-dependent by the new contradiction, partly dependent via bounded shape properness and complex-boundary separation), not an assumption of a generic nonsingular parameter chart.
