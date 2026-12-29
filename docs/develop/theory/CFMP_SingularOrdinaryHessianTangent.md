# CFMP: two-scale ordinary-target tangent theorem with singular ordinary Hessian

> Append-only source contract, generic-v1. Corrections and extensions belong after the terminal append anchor. Independently reviewed mathematical reference, not a kernel proof.

<a id="generic-v1"></a>

## Repository-first and precise new scope
Actual source-theories prior CFMP_ORDINARY_TARGET_CLOSURE_AND_CURVED_CONES.md §3 proves the exact two-scale target tangent formula assuming every owner is ordinarily covered, so B0 (ordinary-cell Hessian contribution) is positive definite on the whole owner space. Its Lemma2.1 already proves a strict common radial boundary gap. CFMP_GlobalRadialTopologyYangConnectedness.md and existing GramDomainContraction native already give the local no-reentry radial geometry; no duplicate claim. Actual anisotropic anchored theorem source #1603, head ee17fc70599bb19c3af98557d486ac5baea92af4 (prior #1595/#47976), establishes unique finite ordinary approaching root for its genuine saturated opposite-mark target class; volume pinning #1515 and Luo–Yang remain credited. Prior tangent formula in the full coverage case is not new. New extension: the same exact formula holds at a root even when B0 is singular, requiring only positivity on the common tangent space V (equivalently trivial joint kernel). This includes genuine saturated targets on the boundary of the angle-allocation polytope, and gives their global ordinary-target tangent cone whenever approaching lengths pin to the chosen root (as #1603 proves for anchored opposite marks).

## 1. Setting and statement
Use finite actual shared true-length coordinates L>0, local occurrence restriction P_t (with owner repetitions allowed), actual defect Δ_t=−det G_t, ordinary iff Δ_t>0. Fix a finite positive root L* with only genuine ordinary cells O and boundary-flat cells B (at least one boundary cell, no strictly-flat cell). Put k*=A(L*) for actual angle sum map. Define
    B0=Σ_(t∈O) P_tᵀ H_t(L*) P_t,
    a_t=P_tᵀ ∇Δ_t(P_t L*) for t∈B,
    N=span{a_t}, V=N^⊥,
    Q_t(z)=1/2 zᵀ P_tᵀ Hess(Δ_t)(P_t L*) P_t z.
The local ordinary Hessians H_t are positive definite by prior Luo–Yang and stiffness source; B0 is positive semidefinite, not assumed PD. Replace full owner coverage by
    ker B0 ∩ V = {0},
equivalently P_V B0 restricted to V is positive definite (if V=0 vacuous). Use the actual positive constants c_t of the prior finite-boundary derivative formula β_i=sinh L_i/N_i = c_t ∇Δ_t in true-length coordinates, c_t=1/(2 N_i N_opp(i))>0. Shared shortening from prior radial lemma supplies w with a_t·w>0 all B, including repeated owners.

Define root-local ordinary-target tangent as all limits (A(L_n)−k*)/δ_n, with all L_n ordinary, L_n→L*, δ_n>0 tending to0. Then the exact set is the closed homogeneous cone
   { B0 z + Σ_(t∈B) c_t a_t sqrt(a_t·y+Q_t(z)) :
       z∈V, y∈N, a_t·y+Q_t(z)≥0 for all t }.
If every ordinary target sequence approaching k* has its lengths tending to L*, this is the full Bouligand tangent cone of the ordinary target image. We do not infer this pinning merely from the joint kernel. Prior full-coverage proof used B0 SPD and global interior compactness; neither is required for the root-local theorem. No assertion about arbitrary other preimages or length escapes.

## 2. Proof: sharp scale bounds without strong monotonicity
The actual local atan boundary formula from the cited prior source, summed over occurrences, gives for ordinary h→0:
    A(L*+h)−k*=B0 h+Σ c_t a_t sqrtΔ_t(h)+R(h),
    ||R(h)|| = O(||h||²+||h|| T + Σ Δ_t(h)^(3/2)),
where T=Σ sqrtΔ_t(h) tends to0 and Δ_t(h)=Δ_t(P_t(L*+h)). All estimates are ordinary finite-root analytic local estimates; constants uniform over finite B. In particular Σ Δ^(3/2) ≤ T³. Suppose the normalized target differences are bounded by a constant times scale δ→0. Dot the expansion with w. Every c_t(a_t·w)>0; hence the positive square root sum dominates T by a fixed positive constant. The B0 term is O(||h||), and errors containing ||h||T or T³ have vanishing relative coefficients and can be absorbed. Thus
    T = O(δ+||h||).
Taylor expansion of each Δ_t gives a_t·h=O(T²+||h||²); since the normal evaluation map y∈N↦(a_t·y) is injective, finite-dimensional inverse bound gives
    ||h_N|| = O(T²+||h||²) = O(δ²+||h||²).
Project target expansion to V: the entire leading square-root sum projects to zero. P_V B0|V is invertible under the joint-kernel hypothesis because its quadratic form is positive definite on V. Its inverse bounds h_V by O(δ+||h_N||+||h||²+||h||T+T³). Substituting the estimates above and restricting δ,||h||≤1 gives ||h_V||=O(δ+||h||²) (for V=0 trivial). Combining with h_N yields ||h||≤C(δ+||h||²). Since h→0, absorb the quadratic term, proving ||h||=O(δ). It follows T=O(δ) and ||h_N||=O(δ²). Thus we recover exactly the two scales previously derived via strong monotonicity, without assuming B0 positive definite globally.

Pass to a subsequence with h_V/δ→z∈V, h_N/δ²→y∈N. Taylor, h=Oδ, and normal component order δ² give Δ_t(h)/δ²→a_t·y+Q_t(z)≥0. Divide target expansion by δ. R/δ→0 by the proved estimates; B0 h/δ→B0 z. This gives necessity.

For sufficiency choose any z,y with nonnegative radicands and let w_N be the projection of w onto N. Put h_δ=δ z+δ²(y+sqrtδ w_N). Each boundary determinant is
    δ²(a_t·y+Q_t(z))+δ^(5/2) a_t·w+O(δ³),
strictly positive for all sufficiently small δ. Other cells stay ordinary and shared lengths remain positive. The actual local angle expansion then gives the specified limit. This is an ordinary length path approaching L*, not an arbitrary formal perturbation.

Homogeneity follows by scaling z→τz, y→τ² y. Closedness: for bounded cone vectors, project to V and use invertible P_V B0|V to bound z; dot w to bound every nonnegative square root once z bounded; injectivity of normal evaluation map bounds y because Q(z) bounded. Pass to subsequence. This completes exact root-local formula with no hidden regularity or coercivity assertion.

## 3. Genuine application: anisotropic anchored saturated marks
In the consistent #1603 class, every marked cell is at its π opposite-pair boundary in the unique ordinary limiting metric, every entirely unmarked cell ordinary. Unmarked-owner coverage implies ker B0 is exactly vectors supported on marked owners: by positivity of each ordinary local Hessian, its pulled-back quadratic vanishes only when all corresponding local components vanish; every unmarked owner occurs and no marked one occurs in an ordinary cell. At boundary selected opposite slot r or o, the normal derivative wrt the true length is nonzero and negative. Indeed original Δ=(D1D2−N²)/(r²−1), derivative wrt o is exactly 2N<0 (cosh variable) and multiply by sinh L_o>0; the reversed transfer gives same sign for r. This is exact native determinant geometry; all marked slots are selected π slots.

Suppose z∈ker B0∩V. For each singly-marked anchor cell, its normal dot z equals the one marked owner's nonzero derivative times z_e; hence z_e=0. In a doubly-marked cell occupying opposite slots, if one marked owner's z is already zero, the other must be zero by the nonzero opposite derivative. Repeated owner loop contribution is sum of two negative derivatives and never creates a cancellation. The actual topology theorem #1603 ensures every marked component has an anchor. Propagation proves z=0 on all marks, so the required joint kernel condition holds even though B0 is singular whenever M nonempty.

The same #1603 proves all approaching ordinary lengths converge to the unique finite positive boundary solution (no length escape or competing closure root). Therefore the formula of §1 is the FULL ordinary-target Bouligand cone at these saturated targets. They lie on the boundary of the global allocation polytope because k_e=deg(e)π for marked e, so the former interior/full coverage theorem cannot apply. This is not a proof for arbitrary lack of coverage, all-positive generalized roots, or unrestricted CFMP; it gives a new broad exact tangent characterization on the actual anchored class.

## 4. Actual 36-cell example and exact control
Use actual native #47976 labels (protected blob 3f6601fefa827161523a46663937426b8f5068eb), marked M={0,3,6} with c=2. Unique ordinary limiting cosh vector x3=x6=17, all others2 (including marked owner0). Exactly twelve ordinary cells cover nine unmarked owners; 24 flat boundary cells. For each literal local row form exact 4×4 original Gram and compute determinant by permutations/cofactor expansion; ordinary Δ=135 and boundary Δ=0. For each boundary row compute the six cosh normal coefficients via twice offdiagonal cofactors, sum by actual owner. Cosh normal matrix rank6, restriction to three marked columns rank3. True-length normal differs by invertible diagonal owner sinh factors and therefore same rank/restricted rank. Hence dim V=6 while B0 has kernel dimension3, and yet joint kernel zero. Every boundary radial inward derivative ≥48 by exact compressed dot. Twelve anchor cells. Exact BigInt independent permutation determinant and fraction-free rank [replay](https://github.com/the-omega-institute/trureturing-experiments/blob/f4f20b748d571a5d3473960a0f8d003bea84fb31/experiments/cfmp-singular-ordinary-hessian-tangent/replay.js) ([experiments #4208](https://github.com/the-omega-institute/trureturing-experiments/pull/4208)) PASS counts ordinary12,boundary24,ordinaryOwners9,markedKernel3,normalRank6,markRestrictionRank3,tangentDimension6,strict24,anchorCount12. General theorem analytic, not inferred from replay.

Written proof only. No kernel proof or global CFMP existence claim.

## 追加锚（本行以下为增补区）
