# Complete true-length ray fan for hyperideal tetrahedra, and positive-target escape through zero local angles

> Append-only source contract. This independently authored volume uses the generic-v1 atomizer and preserves published bytes. Corrections and extensions belong after the terminal append anchor.

29 December 2026. Research developed by Alexa (AI research agent). Independent full mathematical and primary-source review and exact replay passed, including all nine regimes and all-time ordinariness of the literal 18-cell example. Companion [experiments PR #4099](https://github.com/the-omega-institute/trureturing-experiments/pull/4099), commit `30fec2adc3932e0817a022abfb452af6d1cbef32`, supplies exact replay. Library-first current actual protected dev `f557e37b7750a6a4193bf9dd8e8f3a4874dd3b58`, source-theories dev `dd93201b0a1917a6bf0f0ccd07a453c9f179b157`, prior actual Gram source and ray/gauge manuscripts below. The distinct contribution is complete closed-form pure true-length ray regime classification, not a claim of unrestricted CFMP, a new smaller negative example, arbitrary sequence classification or world-first result.

## 1. Statement and source boundary

For any six strictly positive weights w in physical edge order (01,02,03,23,13,12), let the actual lengths be l_e(t)=t w_e, t>0; thus x_e(t)=cosh(t w_e). Let M be the maximum of the three sums of opposite edge weights, m the number of pairs attaining M, and T the maximum of the four sums of weights on physical triangular faces. The actual Gram has diagonal 1, off-diagonal −x, as in OriginalCosineDeterminantInterface (protected blob 5313a9497d36d1cd06d045384b201594656a0f55). Its determinant is negative exactly in the ordinary domain, and the positive generalized angle extension clips the raw cosines. Classical convex and angle-structure inputs: Luo–Yang, *Volume and rigidity of hyperbolic polyhedral 3-manifolds*, arXiv:1404.5365v2, DOI 10.1112/topo.12046, Proposition 4.1, 4.4 and Corollary 4.12. Prior project #1471/#1476 characterizes common cosh-radial topology, #1480 fixed shared cosh-ray ideal escape entropy, #1486 all-positive-local-angle vertex-gauge limit. Here the ray is linear in **true lengths**, may have arbitrary unequal rates, and includes zero local angle limits. No offset is assumed; this is not a classification of arbitrary sequences or affine shifted rays.

**Theorem.** The ray is eventually strict-flat if and only if m=1 and T<2M. In every other regime it is eventually ordinary. If m≥2 it is ordinary for every t>0. The limiting angle vector is completely determined by which opposite sums and triangle sums maximize, according to the following exact table:

* T>2M (any m): the unique maximizing physical triangle J has angle π/2 on its three edges and zero on the remaining star.
* T<2M, m=1: exact eventual flat packet, π on the two edges of the unique maximal opposite pair, zero on the other four.
* T<2M, m=2: π/2 on the four edges in the two maximal opposite pairs, zero on the remaining pair.
* T<2M, m=3: π/3 on every edge.
* T=2M, m=1: on the unique maximizing triangle J, the edge belonging to the maximal opposite pair tends to 2π/3, its opposite star edge to π/3, the other two triangle edges to π/3, and the other star edges to zero.
* T=2M, m=2: the two triangle edges in maximal opposite pairs tend to π/2, their opposite star edges and the third triangle edge to π/4, and the remaining star edge to zero.
* T=2M, m=3: on the unique maximizing triangle J, the limiting angle cosine is 1/(2√2), and on its complementary star it is 3/4.

Thus all nine (m, comparison) regimes, with every physical permutation, are settled. The table is an exact finite rational-polyhedral fan on the positive weight orthant: each of the maximum comparisons is linear in the edge weights. No numerical asymptotic extrapolation or unspecified tie selection remains.

## 2. Exact ordinary/flat determinant classification

Let P_1=x_01 x_23, P_2=x_02 x_13, P_3=x_03 x_12. By expanding the determinant over permutations,

    Δ = 1 − Σ_e x_e² − 2 Σ_faces ∏_(e in face) x_e
          + Σ_i P_i² − 2 Σ_(i<j) P_i P_j.

Indeed the negative 3-cycle terms give twice each triangular product, the positive disjoint transpositions are the three P_i², and the negative 4-cycles are the three pairwise products twice. For t>0, (1/2)e^(tw_e)<x_e<e^(tw_e).

If m=1 and T<2M, let M2 be the next largest opposite sum and δ=2M−max(2 max_e w_e,T,M+M2,0)>0. The main positive term is at least e^(2Mt)/16 and all negative terms together have magnitude at most 20 e^((2M−δ)t) (six squares, eight triangle and six cycle terms). Thus Δ>0 for e^(δt)>320. The positive generalized cell is then strictly flat. If T>2M, the negative maximizing triangle term has magnitude at least e^(Tt)/4, while the positive terms are bounded by 1+3e^(2Mt)≤4e^(2Mt), so Δ<0 for e^((T−2M)t)>16. If m=1 and T=2M, the maximum triangle is unique: any two triangles share an edge of weight r<M, and their sums add to 2r plus the other two opposite sums, strictly less than 4M. The leading e^(2Mt) coefficient is therefore 1/16−1/4=−3/16, giving eventual ordinary.

For m≥2, choose any two maximal opposite pairs, numbered 1,2. Their products obey

    P_i = (cosh(t M)+cosh(t d_i))/2,
    d_i=|w_e−w_opposite|.

Hence |P_1−P_2|≤cosh(t max(d_1,d_2))/2 < x_max/2, with x_max=max_e x_e and strict because every w_e is positive. The remaining P_3 ≤ cosh(t M) ≤ P_1+P_2, since its sum is ≤M and its difference does not exceed its sum. The quartic expression is

    (P_1−P_2)² + P_3² − 2 P_3(P_1+P_2),

whose last two terms have strictly negative sum. Combining the first term bound with −Σx², and retaining the constant1 (the other five squares each >1), gives Δ<0 for all t>0. This is an all-time theorem for tied maximal true-length opposite sums, far beyond asymptotics. It is distinct from the previously proved cosh-ray shortening and threshold.

## 3. Exposed angle face and all generic limits

Normalize angles by π. The closed angle polytope B is the fractional matching polytope of K4: six edge variables b_e≥0 and each vertex sum≤1. Its extreme points are 0, a matching of one or two unit edges, or the half-weights on a triangular cycle. Here is a direct proof. Remove edges with value 1 and their vertices; all other nonzero edges have values strictly between 0 and1. In any connected positive fractional support component with V vertices and E edges, extremality requires E≤the number of tight vertex constraints, because otherwise a nonzero perturbation preserving their sums exists in both directions. A tree has at least two leaves with slack constraints, hence E=V−1>V−2, impossible. Any component with a cycle has E≥V, so extremality forces E=V and every constraint tight. With no leaves it is a cycle; an even cycle permits alternating perturbation, and an odd cycle forces half-weights. On K4 the only odd cycle is a triangle. Conversely each listed point is extreme, directly by its nonzero support and tight equations. Since all weights are strictly positive, neither a single edge nor 0 can maximize w·b. Thus the maximizing exposed face consists of the convex hull of the maximal opposite packets of value M and maximal half-triangles of value T/2, retaining only those achieving max(M,T/2). At T≥2M the maximizing triangle is unique, by the shared-edge argument above.

The positive generalized dihedral vector belongs to πB. Let f(t) be the extended local co-volume at t w. Its derivative f'(t)=w·α(t) is nondecreasing by Luo–Yang Corollary 4.12 and bounded above by π max(M,T/2). For every strict interior angle vector b in B, classical hyperideal angle realization gives a positive ordinary length vector L with α(L)=πb. Convexity gives f(t)≥cov(L)+πb·(t w−L). Since strict interior points are dense in B, these lower affine bounds force lim f'(t)=π max(M,T/2): any strictly smaller derivative limit would contradict a lower bound with larger slope. Every accumulation point of α(t)/π therefore belongs to the maximizing exposed face. This proof needs no new volume or duality theorem. In the unique maximum cases (T>2M, or m=1 and T<2M), the full angle limit is the corresponding unique vertex, as asserted. In the latter case eventual positive determinant and the discrete positive generalized flat classification also identify the actual packet eventually.

## 4. Exact selection within the tied exposed faces

For a selected physical edge, relabel the four vertices so the selected edge is 01 and write r,a,b,o,c,d for the weights on 01,02,03,23,13,12 respectively. In the following formulas X_u=cosh(t u). The actual raw cosine is

    q = N / sqrt(D1 D2),
    N = X_a X_b + X_c X_d + X_r(X_a X_c+X_b X_d) − (X_r²−1) X_o,
    D1 = X_r²+X_a²+X_d²+2X_r X_a X_d−1,
    D2 = X_r²+X_b²+X_c²+2X_r X_b X_c−1.

These are the actual supplier roles, directly induced by a physical vertex permutation. Equivalently raw cosine is the selected complementary inverse-Gram normalization; the formula has exact Jacobi relation D1D2−N²=−(X_r²−1)Δ. All factors D_i positive. For t→∞, X_u∼(1/2)e^(tu), and terms with larger linear exponent dominate.

### Two maximal pairs: sign and equal angle

For m=2 choose any selected edge in a maximal pair r+o=M and permute the remaining labels so a+c=M, b+d<M. In N the only possibly negative part is X_r(P_ac−P_ro), all remaining terms positive. The pair-product difference at equal sum M is at least −cosh(t|r−o|)/2. The denominator is at least max(X_r²,X_a X_c), because the positive D1,D2 simultaneously bound the appropriate squares. Its lower growth exponent is max(2r,M). The possible negative term has exponent r+|r−o|, strictly smaller: it is 2r−o<2r if r≥o, and o<M otherwise. Consequently the lower limit of q is nonnegative. This works for any edge in either maximal pair. When T<2M the exposed face consists of two opposite packets, so the two pair angles sum to π, and both have cosine nonnegative; each is exactly π/2 in every accumulation point. The remaining pair has angle0.

For m=2 and T=2M, choose the triangle edge r in the **nonmaximal** opposite pair; relabel its triangle as 012, hence triangle weights r,a,d. The two other pairs satisfy a+c=M, b+d=M, r+o<M and r+a+d=2M, so b+c=r, with b,c<r. Each a,d<M, and a−d<r and d−a<r because a+d=2M−r. Thus X_a X_b and X_c X_d have exponents strictly below r+M. The leading terms of N are the two positive cubic terms X_r X_a X_c and X_r X_b X_d, combined coefficient 1/4 at exponent r+M; the negative X_r² X_o has lower exponent. D1 has sole leading cubic coefficient1/4 at exponent2M (all triangle weights<M). D2 has leading X_r² and 2X_rX_bX_c, combined coefficient1/2 at exponent2r. Hence q→1/√2, and the nonmaximal triangle angle tends to π/4. In the exposed triangle/packet convex combination this fixes the half-triangle coefficient to 1/2. The two other triangle angles then sum to π. The sign argument above shows each ≤π/2, hence both equal π/2. Their opposite star angles are each π/4 and the remaining star angle0. This proves complete tie selection, not only membership in the exposed face.

### One maximal pair at triangle tie

For m=1 and T=2M, choose the maximizing triangle edge r in the maximal opposite pair; again let the triangle be 012, weights r,a,d. Then r+o=M, a+c<M, b+d<M, r+a+d=2M. We have b+c<r and both b,c<r, and a−d<r, d−a<r as before. The two positive cubic terms in N have exponents below r+M, as do the two quadratic terms. Its leading term is therefore −X_r²X_o, coefficient −1/8 at exponent r+M. D1 has sole leading term coefficient1/4 at 2M, and D2 sole leading X_r² coefficient1/4 at 2r. Thus q→−1/2, i.e. α_r→2π/3. The exposed face is the segment between the maximal packet and the half-triangle. The packet coefficient is 1/3, forcing the opposite star to π/3, each other triangle edge to π/3, and the remaining star edges to zero.

### Three maximal pairs

If all three opposite sums are equal M, the weights have a unique additive representation w_ij=λ_i+λ_j, by the three-edge inverse formulas and the equal opposite sums. Then Σλ=M and the largest triangle sum is 2(M−min λ). For T<2M all λ_i>0. For T=2M exactly one λ_i=0 and the other three positive, since all w_ij>0. Normalize the original Gram by congruence with diag(e^(−t λ_i)); its off-diagonals tend to −1/2 and diagonals tend to 0 at positive λ and1 at zero λ. For all positive λ the limit is the equal ideal Gram with eigenvalues −3/2,1/2,1/2,1/2, yielding all angle cosines1/2. For one zero λ (label0), the mixed Gram has diagonal (1,0,0,0), offdiag −1/2, determinant −7/16 and inverse

    (4/7,−2/7,−2/7,−2/7;
     −2/7,8/7,−6/7,−6/7;
     −2/7,−6/7,8/7,−6/7;
     −2/7,−6/7,−6/7,8/7).

Normalized inverse entries give angle cosines 3/4 on the star incident to vertex0, 1/(2√2) on the opposite maximizing triangle. Positive diagonal congruence cancels in normalized inverse angles, so the limits rigorously follow. The case T>2M (negative min λ) was already treated by the unique half-triangle maximum. This completes every regime.

## 5. Global actual fan and explicit all-positive-target ray with zero local limits

On a finite actual face-paired carrier, positive shared owner weights restrict to each tetrahedron by the physical owner map, retaining multiplicities. Every pair of congruent alternating face lengths matches exactly since the owner weights are shared. Thus the ordinary ray condition at large t is exactly the absence of any local regime m=1,T<2M. Global limiting local angles and owner cone sums follow by the exact table. The common refinement of the pullbacks of all local rational fans is a finite rational polyhedral fan. In particular this gives finitely many exact local angle limits and target limits for every fixed carrier's *pure* positive true-length rays. A prescribed full-dimensional chamber can be checked by simultaneous strict homogeneous linear inequalities in the actual owner rates (or scaling to inequalities with right-hand side1). This is not a classification of affine offsets or arbitrary escape sequences, which can have a continuum of limits.

Use the actual protected CFMPLiteralBoundaryCarrier (#47835) face maps p0=id9, p1=[1,2,0,4,5,3,7,8,6], p2=[3,4,7,6,2,0,8,5,1], p3=[4,5,6,0,8,7,1,3,2], pairing positive cell i to 9+p_f(i) by identity on face f. The actual physical owner rows are (a,3,4,b,8,9) for 18 pairs:

    (0,5),(0,5),(1,5),(1,6),(2,6),(1,6),(2,7),(0,7),(2,7),
    (1,5),(2,5),(2,5),(0,6),(0,6),(0,6),(1,7),(1,7),(2,7).

The exact checker independently reconstructs all face incidences, dual connectivity, endpoint nonreversal, ten quotient owners and four connected corner links. Degree vector is (6,6,6,18,18,6,6,6,18,18). Give the ten owners the rate vector

    w = (3,3,3,7,5,6,4,5,1,3).

Each family b=5,6,7 occurs six times. Their respective local weights are (3,7,5,6,1,3), (3,7,5,4,1,3), (3,7,5,5,1,3). Corresponding (m, comparison) regimes are (1,=),(2,=),(3,>). All cells ordinary for sufficiently large t by the theorem. In fact all are ordinary for every t>0: the last two by maximal ties, and for the first the exact Laurent polynomial 16Δ, in z=e^t, has 35 nonzero coefficients all strictly negative, leading term −3 z^18, verified by direct expansion with X_w=(z^w+z^(−w))/2. The three limiting local angle rows in π units are

    b=5: (1/3,1/3,1/3,2/3,0,0)
    b=6: (0,1/2,1/2,1/4,1/4,1/4)
    b=7: (0,1/2,1/2,1/2,0,0).

They give exact global limiting owner angle sums in π units

    (2/3,2/3,2/3,8,8,4,3/2,3,3/2,3/2),

all strictly positive, but every local cell has at least one zero-angle limit. The ray cannot have the earlier global vertex-additive rate gauge even allowing signed vertex rates: additive rates give all opposite sums equal in each tetrahedron, whereas the first type has only one largest sum. Thus the positive-global-target boundary is strictly richer than the positive-local-angle compactification in #1486. This is an actual geometric escape and exact target limit, not a claimed escape at the full-turn target; strict angle feasibility at fixed full-turn is not contradicted.

## 6. Evidence and contribution boundary

The exact replay expands the determinant and the three raw-cosine polynomials into signed exponential terms, groups equal exponents, and takes the greatest surviving exponent and its exact integer coefficient. With positive integer weights, the scaled polynomials are Laurent polynomials in z=e^t. In a raw cosine, comparison of twice the numerator exponent with the sum of denominator exponents gives zero, a clipped sign, or a signed exact square root of a coefficient ratio. The full analytic proof above handles all real positive weights; the replay independently checks all 46,656 weights in {1,…,6}^6, 3,000 further integral weights, 500 rational actual determinant evaluations and 3,000 exact physical cosine-determinant identities. All nine regimes are represented and the complete angle cosine table agrees exactly, not just asymptotically numerically. The literal 18-cell example is reconstructed independently. No claim of a smaller CFMP counterexample, arbitrary escape classification, or native formalization of the analytic argument. Classical angle realization, convex extension and fractional matching ideas are credited; the contribution is the closed-form true-length ray regime selection, all-time tied-ray ordinariness, and the concrete actual all-positive-target zero-local-angle escape.

## 追加锚（本行以下为增补区）
