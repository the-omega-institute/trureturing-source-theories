# Singular reciprocal stress coefficient: complete ≤4 kernel lines with one projective panel per group

This is the dependent exceptional-case continuation of RT_CPSD_SECOND_ORDER_METRIC_INTERIOR.md. Its metric convexity, supporting functional/Farkas kernel stress, rational density and exact width252 conic construction are unchanged and explicitly invoked.

## Theorem
Let a rational Gram have real symmetric width-three PSD panels. Remove zero panels. All singular panels have rank2, and their distinct kernel lines number at most4. Assume within each kernel group all actual singular panels are proportional by positive real scalars (necessarily rational proportional scales by Gram comparison, although the perturbation proof only needs proportionality). Allow arbitrary additional PD panels. Then M rationalizes width≤252, WITHOUT an independence or direct-sum hypothesis across the kernel groups. This includes all families with at most four nonzero rank-two singular factors and arbitrary PD additions, all stress geometries, and redundant proportional copies. It does not settle nonproportional overlapping kernel group subspaces.

The actual new case is a four-active-line stress with rank-deficient reciprocal coefficient C, excluded from the direct-sum theorem. Credit the preceding stress classification and second-order metric proof; no separate public-open KPI or world-first claim.

## 1. Remaining active-set reductions
As in the base metric proof, if original Gram metric is not interior of the local feasible metric convex hull, a nonzero supporting functional H yields a PSD kernel stress with nonnegative λ_i. Group weighted sums A_g=Σ_{i∈g}λ_i X_i, exactly one positive proportional direction in each active group. Since all singular panels in a group are proportional, the A_g span precisely the active groups. Earlier classification excludes at most two or coplanar active lines, and if three active lines then they form an orthogonal triple; their grouped A_g are diagonal in that orthogonal basis and linearly independent (coefficient matrix C with zero diagonal and positive offdiagonal has det 2C12 C13 C23>0).

If a fourth original but inactive group exists in that three-active case, its positive semidefinite rank2 representative cannot be in the span of the diagonal active A_g: a diagonal rank2 PSD matrix has a coordinate axis as kernel, and this fourth kernel is distinct from all three. Therefore all original group directions are independent and the base direct-sum metric argument applies (or its identical negative supported variation contradicts H). If there are four active lines and C invertible, then the A_g independent by independence of P_g, again the direct-sum case. Hence only four active groups with singular C remain.

## 2. Singular C structure forced by exact signed principal minors
In BOTH four-line stress geometries the base theorem established: every 2×2 principal determinant of C is strictly negative, every 3×3 principal determinant strictly positive; all offdiagonal entries positive; all diagonals negative except possibly the fourth planar/perpendicular corner zero. Thus a singular C has rank exactly3. Its one-dimensional kernel is spanned by γ=(γ_1,…,γ_4)≠0. Every γ_i is nonzero: the principal3 minor C_{−i,−i} is invertible, so a kernel vector with γ_i=0 would vanish. The projectors P_g are independent by the preceding classification, and A=C P. Consequently the sole linear relation among A_g is Σ_g γ_g A_g=0, and any three A_g are independent. Since the entire singular label family is proportional within each group, all its relations arise from these proportionalities and this single cross-group relation.

Choose two indices i,j with γ_i and γ_j of the same sign (at least two among four), and omit any third distinct index p. Set J={1,2,3,4}\{p}, a set of three indices containing i,j. C_J is invertible real symmetric with positive determinant. Its inverse has strictly negative diagonal entries (the diagonal cofactors are the strictly negative principal2 minors) and strictly positive offdiagonals: for distinct g,h,k in J, the offdiag cofactor equals C_gk C_hk−C_gh C_kk, strictly positive since both offdiag factors and C_gh positive and C_kk≤0. Division by det C_J>0 preserves these signs.

The extended supporting operator H from the metric proof is Σ_g P_g⊗A_g. Using A_p=−Σ_{j∈J}(γ_j/γ_p)A_j, write
 H=Σ_{j∈J} R_j⊗A_j,   R_j=P_j−(γ_j/γ_p)P_p.
Because Cγ=0, each C_{jp}=−Σ_{k∈J} C_jk γ_k/γ_p. The actual A_j equation becomes A_j=Σ_{k∈J} C_jk R_k. Hence exactly
 H=Σ_{j,k∈J} (C_J^−1)_{jk} A_k⊗A_j.
This uses only a nonsingular principal submatrix, not an invalid inverse of C.

## 3. Supported perturbation respecting the singular linear relation
Let Z be any nonzero rank-one projector onto the intersection of the two range planes n_i^⊥∩n_j^⊥. Define δ on the singular span by prescribing
 δ(A_i)=γ_j Z,   δ(A_j)=−γ_i Z,   δ(A_k)=0 for k≠i,j.
The unique relation is respected since Σ_g γ_g δ(A_g)=0. Thus it extends linearly and unambiguously to the full W_R by choosing a complement. Every proportional original singular panel varies only within its own original range, so both signs of sufficiently small ε have F0+εδ positive definite on that support, zero on its complementary kernel. Every originally PD panel remains PD for small ε, independently of whether it is a linear combination of singular panels. The first derivative is exactly zero because δ(X_i) is within the corresponding support and the supporting derivative is the genuine PSD-kernel stress.

The quadratic term is the exact restricted inverse form:
 ||Z||_F² [ (C_J^−1)_{ii} γ_j² + (C_J^−1)_{jj} γ_i² − 2(C_J^−1)_{ij} γ_i γ_j ].
Both diagonal summands strictly negative; the last also negative since the chosen γ entries have same sign and inverse offdiagonal strictly positive. So this is <0, contradicting the supporting inequality for arbitrarily small nonzero ε exactly as in the base proof.

Therefore any putative local supporting functional fails, even in the singular C case. The full original Gram metric is interior of the convex hull of arbitrarily nearby feasible real map metrics. Apply the base rational density (add positive functional times I, then rational approximation), robust finite convex hull, rational conic coefficient elimination and four-square block construction, giving width≤4·3·21=252. All proportional labels and extra PD panels preserved exactly in the rational Gram span.

## 4. Additional weaker-than-direct-sum overlap criterion
The same singular-C perturbation works even with nonproportional within-group labels if the only cross-group relation among the whole active singular subspaces is generated by Σ γ_g A_g=0, and every inactive singular group contributes direct-sum directions. Indeed choose a real functional on each selected V_g taking A_g to1, map that V_g to the chosen δ(A_g) times this functional, vanish on other group subspaces. The unique cross-group relation is respected as above, so the map descends from the external direct sum to the actual singular span and all within-group label supports are preserved. This is a sufficient conditional extension at a given supporting stress; to use it globally the condition must hold for every possible supporting stress (or be checked as part of the alternative). The main unconditional one-direction-per-group theorem does not require such an extra test.

## 5. Exact dependent controls
The companion includes two genuinely singular C examples: a reciprocal negative-dot simplex with raw normal vectors realized in a rational positive metric diag(10,8,6), unique relation among their stress panels, and a rational planar triple/perpendicular example with positive cross coefficients (30,3,31) giving singular C. It checks Cγ=0, all principal minors signs, exact grouped basis reconstruction of H, actual rank-two PSD with exact metric, exact zero first derivative and strictly negative quadratic metric value for the relation-preserving supported perturbation, and both signs of small PSD steps. These controls distinguish the singular case from an invertible-matrix computation. The rational positive metric in the first control is only a coordinate model of a literal real Euclidean family (congruence by its real positive square root); trace Gram and PSD are tested exactly in that metric.

Independent full proof audit and separate root exact replay PASS.
