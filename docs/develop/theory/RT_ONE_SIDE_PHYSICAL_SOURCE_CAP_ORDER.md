# Actual one-side pair-only zero forces strict physical used-column budget separation

Dec31 2026. Source-first actual #1599 RT_RECIPROCAL_ANTIPODAL_AXIS_EXTREMAL_RIGIDITY.md blob52f1a656a6c98cf40217a5a2231b0bd616fffcab Part II.1–2 (side balance and extremal covariance), #1524 corrected actual nonuniform signed rank-one row costs/moment conversion, actual protected IncidenceRecoveryCone.lean f3fdd583..., new pair-only zero side orthogonality theorem and singleton interval overlap. This gives a complete obstruction under EQUAL local used-column budgets (or appropriate individual ordering), not under arbitrary row incidence capacities. No remote or compiler.

## Actual setup and column accounting

For finite actual optimizing row positive-price support, write 0<t<1, δ=1−t, C_ij=√(M_ijM_ji)≥t, C_ii=M_ii, G=C−J PSD; G_ij=w_i·w_j. No both-active distinct pair. n_i,k positive integers, q_i=min(n_i,k), d_i=q_i/k, π_i>0 and W_i=π_i/n_i. Actual shifted route M=tJ+B, B≥0. For source COLUMN j define its literal used cost
 U_j=n_j q_j (M_jj−t)+ k Σ_{i≠j} n_i(M_ij−t).
This is the actual physical cost c_ij B_ij with diagonal and cross coefficients from #1524, bounded by source cap γ_j. For C_ij>t, the unique active entry M_ij=C_ij²/t if W_i>W_j, else M_ij=t. C_ij=t gives both M=t; its nonnegative formula C_ij²/t−t=0 agrees with that. If an unpriced label i were present outside the positive support, its own moment zero implies x_i=y_i=0 in every true atom (common support); thus N_ij=0. For positive-price j, active B_ij>0 would require N_ij=k n_i π_j>0 by actual route saturation, contradiction. So no omitted unpriced row contribution to U_j. All identities below are full literal used column costs. If actual source caps are saturated on priced labels, U_j=γ_j; otherwise keep the statements as used-cost comparisons. In particular a uniform LOCAL budget conclusion assumes these caps are saturated/equal, not merely ≤1 or equal global source budgets across multiple rows.

Assume there is at least one positive-price zero and ALL nonzero positive-price labels lie strictly above ALL zero prices or strictly below ALL zero prices. In actual rank2,m≥3 reciprocal singleton pair-only branch this follows from new side orthogonality + singleton overlap no bounded zero-interval theorem. For one positive-price zero, side orthogonality alone suffices (arbitrary multiplicities). Part above case uses actual side-axis n balance from pair-only zero, equivalently take any zero below all nonzero labels; below case needs only price separation, not balance. Let I all nonzero positive-price labels, O all positive-price zeros; both nonempty.

## 1. All nonzero ABOVE: exposed nonzero used cost strictly below every zero

Let j∈I minimize W among nonzero, ties permitted (any tie cross necessarily floor). Set N=Σ_{i∈I} n_i and g=G_jj=||w_j||²>0, C=C_jj=1+g. All nonzero i≠j with strict cross C>t direct into source column j, and floor ties contribute zero. All zeros have smaller W so inactive in column j. Hence
 U_j = k n_j d_j(C−t)+(k/t)Σ_{i∈I,i≠j} n_i(C_ij²−t²).
By actual side balance Σ_{i∈I} n_i w_i=0, so Σ n_i G_ij=0. Expand C_ij²=(1+G_ij)² and include own i=j term before subtracting:
 U_j =(k/t)[N(1−t²)+Σ_{i∈I} n_i G_ij²−n_j(C−t)(C+t−t d_j)].
Actual #1599 PartII.2 gives at exactly this exposed minimum-W nonzero above a pair-only zero
 Σ_{i∈I} n_i G_ij²≤n_j g(C−t d_j).
For clarity, this inequality follows directly from true column vector balance Σ_i G_ijL_ij=0, baseline strict comparison L_ij=(kπ_j/t)n_i C_ij, floor cap same RHS with G negative, own exact L_jj=k n_jπ_j d_j, and n-weight side balance cancels the linear G term. Zero features G=0, all other nonzero W≥W_j. No separate deficiency or absence of floor ties needed.
Substitute into used cost inequality. Exact difference identity:
 (C−t)(C+t−td_j)−g(C−td_j)
   = δ(C−td_j)+t(g+δ)>0,
since C−td_j≥1−t>0, δ,t,g>0 and d_j≤1. Thus with baseline V=(k/t)N(1−t²),
 U_j ≤ V−(k n_j/t)[δ(C−td_j)+t(g+δ)] < V.
Every zero o∈O receives strictly active C_io=1 crosses from ALL nonzero i (above it), each M_io=1/t. Own M_oo=1, q_o>0, and all other contributions nonnegative, hence
 U_o ≥ V+n_o q_o δ > V.
Therefore for ALL positive-price zeros o,
 U_o−U_j ≥ n_o q_o δ+(k n_j/t)[δ(C−td_j)+t(g+δ)] >0.
This is exact quantitative physical source-cap separation, including arbitrary nonzero multiplicities/radial levels in a one-side row. The global row cap≤1 can only further restrict V, not erase this strict ordering.

## 2. All nonzero BELOW: exposed nonzero used cost strictly above every zero

Let j∈I maximize W among nonzero. All other nonzero contributions to its column vanish (strict active directs toward lower W; floor ties zero), every zero above j sends C=1 cross into j with M=1/t. Let N_O=Σ_{o∈O} n_o, V_O=(k/t)N_O(1−t²). Then exactly
 U_j=V_O+n_j q_j(C_jj−t)>V_O.
For every zero o, no nonzero row contributes into its column (all lower W); only some other zeros of higher W contribute, each C=1 and M=1/t. Their total ≤(k/t)(N_O−n_o)(1−t²). Own zero cost n_o q_oδ. Thus
 U_o ≤ V_O− k n_o δ[(1+t)/t−d_o] < V_O,
because (1+t)/t>1≥d_o. Hence for ALL zeros o,
 U_j−U_o ≥ n_j q_j(C_jj−t)+k n_o δ[(1+t)/t−d_o]>0.
No side covariance or full Schmidt assumption required in this direction.

## 3. Consequence and exact scope

Every actual rank2,m≥3 singleton reciprocal all-pair-only zero row (in particular remaining exact-three-level class) has the two alternatives above. It therefore CANNOT have all positive-price local used-column costs equal. If source caps γ_j are saturated for positive prices (usual actual complementary optimum) and those LOCAL row source caps equal, such a row is excluded outright. More generally the strict inequalities exclude any ordering of saturated local caps opposite to the required above/below direction at the exposed nonzero label, with exact displayed margins. In arbitrary incidence recovery, local capacities need not be equal and actual π prices need not monotonically order budgets, so no unrestricted closure claimed. Global source budgets shared among rows are NOT automatically equal local caps; this distinction is essential. This theorem removes an actual finite-t one-side homogeneous-cap subcase, not merely a geometric relaxation. In higher rank its above formula applies when all nonzero on one side of all zeros with pair-only balance; below formula applies whenever all nonzero below all zeros under actual no-lock order. Orthogonal two-side decompositions are outside this one-side conclusion.

Exact companion verifies literal cross cost expansion, covariance-cancellation subtraction, both strict cost margins and a uniform-cap incompatibility sign across synthetic admissible scalar panels (not full actual optimizing row realizations).
