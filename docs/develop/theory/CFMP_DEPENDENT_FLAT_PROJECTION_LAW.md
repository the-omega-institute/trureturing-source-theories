# Dependent flat determinant normals: universal local projection law with quadratic length error

Companion to jan03-cfmp-flat-interface-complementarity-proof.md (final source SHA 1dd01a319a64b4cd37058dfa853b92918a6f6bfb99ed3f549217e2caf92df76b). Its independent-normal analytic interface source is unchanged. Here we REMOVE the independence assumption for the sharp leading metric law and second-order generalized-volume law. All other hypotheses remain: finite positive base lengths, finitely many determinant-zero boundary-flat cells, ordinary exterior covers every quotient owner. No statement about points at infinity, strict-flat-only owners, unrestricted min6 or full turns. No new KPI.

Primary and protected inputs are the same actual Luo–Yang extended convex covolume/physical Schläfli and ordinary positive Hessian; protected OriginalCosineDeterminantInterface and #1480 exact truncation-area identity. The preceding source supplies the analytic square-root form, factor λ_i>0, strict negative sum of every owner-collapsed h_i, and existence/uniqueness/Lipschitz actual generalized root from exterior strong monotonicity. Its independence was NOT needed for those preliminary facts. The new result here uses finite-dimensional polyhedral quadratic projection only; no nonsimple Gram branches or anonymous optimization system replaces the actual geometric map.

## Theorem
Write k0=C(l0), J=DC0(l0)>0, G for matrix of determinant gradient rows g_i^T (not assumed independent), and e=(1,…,1) on owners. Let
\[
\mathcal K=\{u\in\mathbb R^E:G u\le0\},\qquad
U(h)=\operatorname*{argmin}_{u\in\mathcal K}\left(\frac12u^TJ u-h^Tu\right).
\]
This is the J-orthogonal projection of J^{-1}h onto the closed polyhedral cone K. Then the unique actual generalized cone root near k0 satisfies the uniform expansion
\[
l(k0+h)=l0+U(h)+O(\|h\|^2).
\tag{D1}
\]
Every marked determinant on the ordinary side satisfies 0<Q_i(l(k0+h))=O(||h||²); no simultaneous positive square-root cancellation is possible. The root has Hadamard directional derivative U(w) in every direction w, including degenerate normal dependencies. The homogeneous Lipschitz function U is piecewise linear on the finite polyhedral projection fan, which now handles possibly dependent and redundant rows. We do not infer exact analytic active-set sectors in the dependent case.

The generalized angle-volume maximum (actual cone volume whenever all cells ordinary) has uniform expansion
\[
V_*(k0+h)=V_*(k0)-\frac12 l0^T h-\frac14\|U(h)\|_J^2+O(\|h\|^3).
\tag{D2}
\]
In particular the actual generalized cone inverse is not Frechet differentiable at any such point with at least one marked boundary-flat cell, and the generalized angle-volume maximum does not have a second Frechet derivative there. Nonetheless it is C^{1,1} with precise second directional expansion. This extends the prior independent-interface rank-one/multi-rank formula without any normal-independence assumption.

## Proof

For each marked cell use the exact previous local formula (now putting s_i=0 when Q_i≤0)
\[
C(l)=C_0(l)+\sum_i s_i v_i(l,Q_i(l)),\qquad
s_i=\sqrt{\max(Q_i(l),0)},\qquad
v_i(l0,0)=λ_i g_i,\quad λ_i>0,
\]
where in this section g_i is a column when used in a vector expression (G has rows g_i^T). At each individual cell its four link deficits emerge with strictly positive √q coefficients by the exact finite-positive link triangle formula, while its packet angle sum is 2π. Thus sum of the six local h_i at the base is strictly negative; owner projection sums components without changing this total. Hence e^T v_i(l0,0)<0 and consequently g_i^T e<0 for all i. There are finitely many marked cells. Shrinking the neighborhood, one uniform a>0 satisfies e^T v_i(l,Q_i(l))≤−a on every ordinary marked occurrence there. In particular the determinant normal cone has no nontrivial positive cancellation, whether or not its rows are linearly dependent. Also K has nonempty interior, since G e<0.

From the preceding strongly monotone local existence/uniqueness proof the actual root is Lipschitz: with u=l(k0+h)−l0 and ε=||h||, ||u||≤C ε. Its exact cone equation gives
\[
h-(C_0(l0+u)-C_0(l0))=\sum_i s_i v_i(l0+u,Q_i(l0+u)).
\]
Dot with e. C0 is analytic and the right side has each summand's e component ≤−a s_i. Therefore Σ s_i≤C ε; thus individually Q_i^+=s_i²=O(ε²). This step is important: even if G has dependent rows, the physical signed angle increments cannot cancel to permit a larger positive Gram opening.

Analytic Taylor expansion of C0, Q_i and v_i gives, uniformly as h→0,
\[
J u+G^T y=h+O(ε^2),\quad y_i=λ_i s_i\ge0,
\qquad
Q_i(l0+u)=g_i^T u+O(ε^2).
\]
For i with y_i>0 the last relation has Q_i=s_i²=O(ε²), so |g_i^T u|=O(ε²). Otherwise Q_i≤0 and therefore g_i^T u≤O(ε²). Define a small perturbation w'=J u+G^T y=h+O(ε²) and constraint RHS vector c by c_i=g_i^T u when y_i>0, and c_i=max(g_i^T u,0) when y_i=0. Every c_i=O(ε²), including possibly negative active c_i, because the respective bounds above hold. Then (u,y) satisfies the EXACT KKT conditions for
\[
\mathsf P(w',c):\quad\min_{Gx\le c}\tfrac12x^TJx-(w')^T x:
\quad J u+G^T y=w',\;G u\le c,\;y\ge0,\;y_i(g_i^Tu-c_i)=0.
\]
Thus u is its unique minimizer.

For completeness the map x(w,c) solving this quadratic problem is globally Lipschitz for our fixed J,G, despite dependence of rows. First G e<0 ensures every RHS c has a strictly feasible point (large multiple of e). Strict positive definite quadratic coercivity gives unique Euclidean minimizer. The standard first-order normal cone description for a finite polyhedron (or Slater KKT) gives nonnegative multipliers supported on active rows. Any vector represented by a nonnegative combination of active row vectors can be represented using an independent subcollection: if a support is dependent, choose a nonzero real relation, change its sign so some coefficient is positive, and subtract the largest allowed multiple from the positive weights while leaving all weights nonnegative; at least one support entry vanishes, and the represented vector is unchanged. Iterate. This elementary conic Carathéodory elimination yields an independent active set I (possibly empty).

For such I, solve its exact equality-constrained KKT system. With J^{-1}=A,
\[
x_I(w,c)=A w-A G_I^T(G_I A G_I^T)^{-1}(G_I A w-c_I),
\]
and multipliers (G_I A G_I^T)^{-1}(G_I A w-c_I). The inverse exists by independence; empty I means x=Aw. These are linear functions of (w,c). The region where that candidate is the solution is specified by its multipliers ≥0 and Gx_I≤c, a closed convex polyhedral cone. By the KKT argument these finitely many cones cover all (w,c). On overlaps the candidates agree by uniqueness. Hence the solution map is continuous and globally Lipschitz: on any straight segment in parameter space, intersections with the finitely many convex cones are intervals, so partition at their finitely many endpoints and bound each subsegment by the maximum of the finitely many linear operator norms. This proves the Lipschitz assertion without a full-row-rank assumption or an implicit uniform multiplier bound.

Apply it to (w',c) versus (h,0); their difference is O(ε²). We conclude u=U(h)+O(ε²), exactly (D1). Homogeneity U(τh)=τU(h) for τ≥0 follows by scaling the conic constraints and the quadratic objective. The map is Lipschitz and piecewise linear by the preceding construction. Thus (D1) directly yields Hadamard directional differentiation for h=τw_τ, τ↓0 and w_τ→w. Note that rows which are linearly dependent may have nonunique target multipliers; the metric projection itself is always unique because J>0.

For generalized volume, the prior source proved ∇V_*(k)=−l(k)/2 using the actual extended covolume minimizer and dual identity; it remains valid here because that proof used only exterior coverage, not independent normals. Integrating along k0+τh and using uniform (D1) with homogeneity,
\[
V_*(k0+h)-V_*(k0)=-\frac12\int_0^1 l(k0+τh)^Th\,dτ
=-\frac12l0^T h-\frac14 U(h)^Th+O(\|h\|^3).
\]
KKT of U(h) gives h=J U+G^T y with y≥0 and y_i g_i^T U=0, so h^T U=||U||_J². This proves (D2). The expansion uses only actual cone roots; flat-side volume is not misidentified as actual geometric manifold volume.

Finally G has nonzero rows, K has nonempty interior (G e<0), and is a proper subset of the Euclidean space. On the nonempty open set of target directions with J^{-1}h∈int K, U(h)=J^{-1}h; at any direction with J^{-1}h outside K, U(h) differs. If the actual inverse were Frechet differentiable at k0, its derivative would agree with J^{-1} on that open set and thus everywhere, contradicting (D1). If V_* had a second Frechet derivative, its quadratic second-order term would have to be −h^T J^{-1}h/4 on that open set, hence everywhere. But outside K, J-orthogonal cone projection gives ||U(h)||_J²<||J^{-1}h||_J² (Pythagorean identity: projection residual J-orthogonal to U by conic homogeneity and KKT). This contradicts (D2). Thus both claimed nonsmoothness results hold also through multiple dependent determinant normals.

This result is stronger than the previous independent-normal tangent fan because it does not assume any independence and yields a uniform second-order length error and cubic volume error. The exact analytic active-sector descriptions from the earlier theorem still require independence and are not claimed here. All finite-positive actual geometric and generalized-root conditions, exterior coverage, and boundaries of applicability remain as stated.

## Actual dependent-normal nonvacuity with all rows distinct and nonredundant

The previous independent-flat source used unbranched covers of Feng–Lin's exact 175-cell carrier. Here the dependent projection theorem also has genuine arbitrarily large examples with *distinct* dependent normals, via a concrete new face-voltage choice on that same certified carrier. No numerical geometric construction is assumed.

Use Feng–Lin 2610.25217v3 Appendix A, Table1 and (A.1),(A.2), Proposition A.1. In their ordering F=(P0,P2,P1,P3), its two axial owners X,Y are the distinct edges of orbit0, each appearing once in F; common transverse owner Z is unique orbit1 and all four transverse slots of F belong to Z. Every marked owner has at least one exterior occurrence (indeed each axis five and Z sixteen). Choose the following three DISTINCT paired faces:
1. Face 012 of F=(P0,P2,P1), attached to the first sector of the X fan. It contains X once, Y not at all.
2. Face 023 of F=(P0,P1,P3), attached to the appropriate end sector of the Y fan. It contains Y once, X not at all.
3. The lateral face at side u=1 of B_{0,0}. Table1 row k=0 has τ_1=36* (the paired side of B_{2,12}); face (o,b2,b0) uses positions 03,01,13 whose exact orbit labels are 13,1,25. Thus it contains Z once and neither axial owner.

Assign sheet increments on these three directed face pairings with reversed sign on their partners, all other increments zero, in Z/d for any d≥2. Around each oriented edge-link circuit the meridian shift is the sum of the directed face increments along the literal sectors. The 3×3 matrix from these chosen increments to the three shifts of X,Y,Z is triangular with diagonal ±1: columns 1 and 2 affect respectively exactly one crossing in X and Y and none in the other; column 3 affects neither X nor Y and exactly one crossing in Z. The Z coefficients in columns1,2 can be any signed integer sums of the two transverse occurrences on those faces, but do not alter triangular invertibility. The ±1 statements hold since each cited face has exactly one occurrence of the specified owner on that side, hence that arc in the actual edge-link circle is traversed exactly once. Therefore one can realize **any prescribed three shifts** modulo d; no hidden homology assumption about all the other edge shifts is needed, because those shifts are left free.

The face pairings with these sheet increments give an actual cyclic branched cover of the truncated carrier, by the same local construction as Feng–Lin §5.3: local sectors around an edge of shift j fall into gcd(d,j) lifted cycles, each having original degree times d/gcd(d,j). The base edge circuits preserve endpoints (Appendix A.2), so their lifts preserve endpoints. The local covering along an interior transverse edge disk is the corresponding cyclic branched-disk cover, including each endpoint on the truncated boundary. Away from these edge arcs the lifted face gluings define an unbranched cover. It is connected whenever a meridian shift is 1 (connects all sheets over a local sector and the base face adjacency is connected). Link surfaces are branched covers of the base closed oriented genus29 link, with branch points only at the lifted truncated edge endpoints; each nonempty component has negative Euler characteristic by Riemann–Hurwitz, since χ(base)=−56. In fact a shift-one owner has a full-cycle local endpoint monodromy, so the punctured link lift is itself connected. Orientation is inherited from the base face pairings. No separate claim about the target sums being full turns; the induced cone angles can exceed 2π.

Lift the plane-independent shared radial lengths at the exact boundary parameter s0 from the preceding source §6 (Feng–Lin's certified strict-flat root, protected #1471 radial unique threshold). Every F lift has determinant zero there, all other lifted cells ordinary, and every lifted owner has an ordinary exterior occurrence because the full edge circuit is a cover of its base circuit. Thus the current projection theorem applies.

For a first example choose shifts (1,1,1). All X lifts merge into one owner, and similarly all Y and all Z lifts. Every marked F lift has exactly the same six owner labels and hence exactly the same determinant function in lifted owner-length variables. There are d marked boundary cells with rank-one owner determinant normals, for arbitrarily large d. This illustrates actual complete dependence, although the interfaces coincide.

A stronger example takes d=pq with coprime integers p,q≥2, and prescribed shifts (p,q,1). Then X has p owner cycles labeled by sheet coset modulo p, Y has q labeled modulo q, and Z has one. The marked occurrence of each axis within F is unique, so with the initial sheet numbering on this single F occurrence, its owner label is exactly that sheet's coset; any different convention merely permutes the respective coset labels. All four transverse slots have the same Z owner. By CRT the d marked F lifts correspond bijectively to every pair (i,j)∈Z/p×Z/q. Their global determinant gradient rows, in the coordinates of the p lifted X owners, q lifted Y owners, and single Z owner, have the exact pattern
\[
g_{ij}=a,e_i+b,f_j+c,w,
\]
where a,b are the two negative nonzero axial derivatives of q and c is the sum of its four positive nonzero transverse derivatives. These signs follow from equation (2) in the previous source: g is a positive multiple of h, whose signs are minus at the π slots and plus at the zero slots. There are no other nonzero coordinates.

All pq rows are distinct; their span has dimension exactly p+q−1: differences in i generate the p−1 independent zero-sum X directions, differences in j the q−1 Y directions, and one base row adds an independent direction (its Z component is nonzero). Every row is extreme among the positive normal rays, i.e. cannot be a nonnegative combination of the other rows: a row on a different i or different j has a strictly negative component on an axis coordinate where the desired row is zero, and no row has positive contribution on any axis coordinate to cancel it. The same argument shows no distinct row is positive proportional to it. Thus these are genuine distinct nonredundant **dependent** determinant inequalities, not just repeated copies of one interface. For example p=2,q=3 gives six boundary-flat cells and normal rank4 on an actual connected carrier of 1050 tetrahedra; arbitrarily large distinct-dependent collections follow. The projection law (D1),(D2) applies and captures their actual local generalized inverse, while independent-normal analytic sector assertions are intentionally not transferred. This is geometric nonvacuity of the dependent extension, not a new full-turn negative example, not an assertion of reaching such targets along the straight near-ideal full-turn interpolation, and no separate public KPI.
