# CFMP: two further singular tangent mechanisms beyond joint-kernel injectivity (Dec29)

<a id="generic-v1"></a>

## Source and new question
Protected source-theories #1607 CFMP_SingularOrdinaryHessianTangent.md (head859a7e66...) establishes the exact two-scale root-local ordinary-target cone under ker B0∩V=0, and full target tangent when ordinary approaching lengths pin (actual anchored #1603). Prior #1438 full ordinary coverage and radial boundary gap; CFMP_GlobalRadialTopologyYangConnectedness and GramDomainContraction already own radial no-reentry/shortening. We do not re-claim them. New question: what if the joint kernel W=ker B0∩V is genuinely nontrivial? Two separate sufficient mechanisms: (1) quadratic incompatibility (conditional new general theorem, no known literal example as of this proof); (2) independent tuning of active defects using only the unordinary-covered owners (actual realizable, exact polyhedral root-local tangent). Neither is a full arbitrary singular tangent classification or unrestricted CFMP.

Use exactly the actual geometry of #1607: finite positive root L* with ordinary cells O and only boundary-flat cells B (no strict-flat cells); shared true-length P_t, defect Δ_t=−det G_t, A actual angle sums, k*=A(L*), B0=Σ ordinary pulled-back Hessians positive semidefinite, normals a_t, N=span normals, V=N^⊥, Q_t(z)=1/2 Hessian-defect quadratic. Prior exact local expansion:
    A(L*+h)−k*=B0 h+Σ c_t a_t sqrtΔ_t(h)+R,
 c_t>0, with R=O(||h||²+||h|| T+T³), T=Σ sqrtΔ_t. There is common inward vector w with a_t·w>0 from prior actual shared radial lemma. The definitions and coefficients include actual occurrence multiplicities. Root-local tangent means normalized target limits for ordinary lengths tending to THIS L*, not every sequence approaching k* in target space.

## 1. Quadratic-transversality theorem (conditional, no claimed actual example)
Let W=ker B0∩V, possibly nonzero, and U=V∩W^⊥. Assume for each nonzero ω∈W, Q(ω)=(Q_t(ω))_B is not in the image of the normal evaluation map N→R^B, y↦(a_t·y). Equivalently some real linear normal dependence λ, Σλ_t a_t=0, has Σλ_t Q_t(ω)≠0. Compactness of the unit sphere in W makes the quotient-norm of Q uniformly positively separated from zero there. For W=0 condition vacuous.

Under this hypothesis the exact root-local ordinary-target tangent is still precisely the #1607 two-scale formula
    { B0 z+Σ c_t a_t sqrt(a_t·y+Q_t(z)):
       z∈V, y∈N, a_t·y+Q_t(z)≥0 all t }.
Moreover it is closed even though B0|V has kernel W. For full target tangent, ordinary approaching lengths must separately converge to L* as in #1607.

Proof of sharp scales. Take ordinary h→0 with normalized target differences bounded at scale δ→0. Write H=||h||, h=h_W+h_U+h_N. Dot common inward w in the angle expansion: B0 h_W=0, all coefficients c_t a_t·w strictly positive; absorb error terms H T and T³. Thus
    T=O(δ+||h_U||+||h_N||+H²).
Taylor of defects, injective normal evaluation map on N, gives
    ||h_N||=O(T²+H²).
The quadratic form B0 is positive definite on U, since W was exactly the joint kernel. Project angle expansion to U (orthogonal to N and W), invert P_U B0|U since PD, and bound the h_N term. This yields
    ||h_U||=O(δ+||h_N||+H²+H T+T³)
            =O(δ+H²+T²)
using 2HT≤H²+T² and small T. Substitution and absorption of T² gives T=O(δ+H²), then U,N=O(δ+H²). If H/δ were unbounded, along a subsequence H>0, δ/H→0, h/H→unit ω∈W, since U/H,N/H→0. Also T/H→0. For every normal dependence λ, Taylor gives
    λ·Δ(h)/H² = λ·Q(h/H)+O(H) → λ·Q(ω),
where the first-order term vanishes identically. But every Δ_t(h)≤T²=o(H²), so this limit is zero, contrary to quadratic transversality. Therefore H=Oδ, T=Oδ, h_N=Oδ². The two-scale limit and constructive sufficiency now follow exactly as #1607: pass h_V/δ→z, h_N/δ²→y, or use h_δ=δ z+δ²(y+sqrtδ w_N).

Closedness without joint-kernel injectivity: suppose cone vectors bounded. Decompose z=z_W+z_U. Projection onto U bounds z_U by invertibility, since B0 z_W=0. Dot w bounds all nonnegative square roots with z_U bounded. Their square tuple is a_t·y+Q_t(z). If ||z_W|| unbounded, apply the quotient modulo image normal evaluation, divide by ||z_W||² and pass to unit ω∈W; bounded square tuple would force Q(ω) in image, contradict assumption. Hence z bounded; then y bounded by injectivity and pass subsequence. Homogeneous as before.

This is a conditional mathematical extension. A preliminary finite grid search of actual #47976 carrier coshes {2,5,17} across 3^12 choices found 12,455 admissible with at least one flat cell, only nine with nontrivial joint kernel; none had a one-dimensional quadratic obstruction in diagnostic RREF. That negative search is not a proof of impossibility on actual carriers and not counted as a certificate. The second mechanism below has genuine exact literal witnesses and no vacuity.

## 2. Independent-defect tuning using unordinary-covered owners (actual theorem)
Let F be the coordinate subspace of ordinarily covered owners and U=F^⊥ its uncovered-coordinate complement. Then B0 supported on F, positive definite there, and ker B0=U exactly (each ordinary local Hessian SPD and actual occurrences cover F). The ordinary-cell angle sum is a smooth function of h_F alone and has no component in U, not merely to first order.

Group boundary cells whose actual defect functions agree in a neighborhood of L*, e.g. identical six owner rows. Group g has common analytic defect D_g and common actual gradient a_g. The flat contribution in the angle expansion is
    Σ_g C_g a_g sqrt(D_g(h)) + O(H T+T³)
with C_g=Σ_(t in g)c_t>0 and T=Σ_g sqrt(D_g(h)); finite multiplicities are retained. Here the remainder is for the flat contribution only; ordinary-cell remainder separately O(||h_F||²). Assume exact surjectivity of the uncovered-owner restriction
    A_U : U → R^G,       u↦(a_g·u)_g.
This allows nonzero W=ker B0∩V=ker A_U and does NOT imply quadratic transversality. Then the exact root-local ordinary-target cone is the closed polyhedral set
    { B0 z+Σ_g C_g a_g s_g : z∈F, s_g≥0 },
equivalently F+cone{a_g}. Its linear dimension is dim F+|G| (a_g projections into U independent). In particular if all cells are flat, O empty, F=0, and normals independent for distinct active defect functions, the cone is the nonnegative span of their actual normals despite a large joint kernel.

Necessity. Use surjectivity to pick w∈U with a_g·w=1 for all g. Dot the actual angle difference with w: ordinary contribution exactly zero, all leading flat coefficients positive. Absorb O(H T+T³) relative to T. A bounded normalized target difference at scale δ gives T=Oδ, without needing H=Oδ. Now use the full ordinary-coordinate part of the expansion:
    P_F(A−k*)=B0 h_F+O(T)+O(||h_F||²)+O(H T+T³).
Invert B0 on F (if F=0 vacuous), absorb ||h_F||², obtaining ||h_F||=Oδ. Thus along a subsequence h_F/δ→z∈F and sqrt(D_g)/δ→s_g≥0. Other h_U may be much larger than δ, but H→0 by root-local hypothesis, making the flat remainder/δ vanish; ordinary remainder/δ also vanishes. This produces exactly the displayed cone. The key improvement over simply substituting singular B0 into #1607 is that no bound on the invisible joint-kernel motion is needed.

Sufficiency. Choose a complement U0 of ker A_U in U, so A_U|U0 is a linear isomorphism onto R^G. Define the analytic defect map D(h_F,u0) with other uncovered coordinates fixed at the root. Its u0 derivative at zero is invertible. The analytic implicit-function theorem gives a local solution u0=u0(h_F,d) of D(h_F,u0)=d for arbitrary small h_F and d, with u0(0,0)=0 and u0=O(||h_F||+||d||). Given z∈F,s≥0 set h_F=δ z and d_g=δ²(s_g²+δ)>0, taking δ small. Then h→0, all boundary cells become genuine (strict defect positive) and original ordinary cells remain ordinary by openness. The local angle expansion yields the desired target tangent, including zero s coordinates because sqrt(s²+δ)→s. All h displacements are shared owner lengths, so genuine face compatibility is unchanged. No independent local angle allocation is substituted.

Closedness: projections P_U a_g are linearly independent by surjectivity, so bounded cone vectors bound all s_g by a finite-dimensional inverse estimate, then bound B0 z and z∈F. Pass subsequences. Direct sum and dimension follow from that same independence and B0 F=F.

## 3. Literal actual four-tetrahedron witnesses (full and partial ordinary)
Use two plus and two minus truncated tetrahedra with opposite orientations, plus i face f paired to minus 2+p_f(i) by identity on face labels, p0=[0,1],p1=[1,0],p2=p3=[0,1]. Actual ordered edge slot convention (01,02,03,23,13,12). Quotient owner arrays by direct face unions:
    [0,1,2,3,4,5], [6,1,2,3,7,8],
    [0,1,2,3,4,5], [6,1,2,3,7,8].
Connected dual; no edge endpoint reversal since vertex labels fixed. Five connected vertex links with (V,E,F)=(4,6,4),(3,3,2),(4,6,4),(4,6,4),(3,3,2), all orientable spheres (identity gluing of oppositely oriented tets; edge circuits cyclic and unreversed). Thus actual genuine finite face-paired topological carrier, not an arbitrary incidence matrix. We permit these degree-two/four cone carriers; no minimum-valence or nonsingular hyperbolic existence claim.

Pin cosh x3=17, all others2. Every cell boundary-flat with π on the opposite slots 01,23; two distinct actual Gram functions A,B, each twice repeated. Normals in cosh coordinates are proportional to
    a_A=(-6912,1728,1728,-432,1728,1728,0,0,0),
    a_B=(0,1728,1728,-432,0,0,-6912,1728,1728).
The displayed integer rows are eight times the true cosh coefficients (using 2G cofactor expansion); common nonzero positive scaling does not affect rank nor cone. Passing to true lengths multiplies by common positive diagonal sinh factors. Independent because owner0 only in A, owner6 only in B. B0=0, U dimension9, rank2, W dim7. Exact root-local target tangent therefore the nonnegative cone generated by these two actual true-length normals, not an unspecified nonlinear set.

Partially ordinary variant: keep same x except owner6=3/2. Then A remains boundary flat, B ordinary with exact Δ=360 by original Gram. The two B cells cover owners {1,2,3,6,7,8}, F dim6, U owners {0,4,5} dim3. Unique active defect function A has nonzero normal on uncovered owner0, so restricted rank1, W dim2. This is a genuine B0 singular but nonzero ordinary-Hessian example; exact root-local cone is F+R≥0 a_A, dimension7 in nine-owner target space. Neither example has strictly positive target: in the fully flat case transverse owner sums are zero, and in partial ordinary case uncovered transverse owners4,5 have zero sums. These are permitted nonnegative generalized targets and genuine ordinary approaching paths by the theorem, not positive-target or full-turn claims. Nor is full target tangent asserted absent separate convergence of approaching lengths.

Exact BigInt replay sibling dec29-cfmp-uncovered-defect-surjectivity-replay.js reconstructs all 24 face transports, owner and vertex quotients, five link tuples, scaled original determinant (2G gives factor16), actual cofactor gradients and both restricted ranks via explicit owner columns. PASS exact all-flat defects 0,0,0,0 and partial 0,5760,0,5760 scaled, W dimensions7 and2. General proofs above are analytic, not inferred from tests. No native, no unrestricted CFMP or public registration claim.

Independent lead review checked actual prior #1607 local angle expansion and ordinary-coordinate support, the two-scale estimates, normal quotient compactness, exact implicit-function construction, multiplicities, and literal face-paired finite witnesses; replay PASS. [Exact companion experiment #4220](https://github.com/the-omega-institute/trureturing-experiments/pull/4220), [sealed replay](https://github.com/the-omega-institute/trureturing-experiments/blob/cf02ec83b08237ba84baf2b861624d49afd43224/experiments/cfmp-uncovered-defect-surjectivity/replay.js).

## 追加锚（本行以下为增补区）
