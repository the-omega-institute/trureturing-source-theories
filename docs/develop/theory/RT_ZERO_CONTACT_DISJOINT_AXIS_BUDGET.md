# Exact zero-contact graph compression and joint Schur budget for actual reciprocal singleton recovery

Dec31 2026. Prospective statement dec31-rt-zero-contact-disjoint-axis-budget-prereg.md. Source-first actual protected #1599 RT_RECIPROCAL_ANTIPODAL_AXIS_EXTREMAL_RIGIDITY.md blob52f1a656a6c98cf40217a5a2231b0bd616fffcab (actual moment conversion, strict active price order, pair-only side balance), original #1524 route moment orientation, actual IncidenceRecoveryCone.lean f3fdd583..., #1571 full zero-simplex exclusion for rank2. Uses previous singleton interval overlap theorem for global zero-block separation, not for the basic compression. New exact jointly coupled graph resource criterion for the zero-containing part of an actual law, not sufficient for the remaining nonzero-only moments or unrestricted RT. The familiar comparison-matrix/2-sparse factor characterization is elementary and supplied below; new attachment is actual pair-only recovery support and literal budget/price coefficients.

## 1. Actual zero-containing support has compressed arity at most two

Take actual finite positive-price row, G=C−J PSD rank2 (argument also works in any rank where pair-only zero support holds), 0<t<1, δ=1−t, C_ij=√(M_ijM_ji)≥t, no doubly active distinct pair. True atoms have z_i=x_i y_i≥0, gauges h_i>0 on support, ∑ z_i v_i=0 for normalized feature v_i=wfeature_i/√δ, and pair absolute log-gauge separation r_ij=log(C_ij/t). Actual L=∑ z z^T (absorbing nonnegative weights into factors), L_ii=k n_iπ_i d_i with d_i=min(n_i,k)/k, strict cross C>t gives L_ij=(k/t)n_i n_j C_ij min(W_i,W_j), W_i=π_i/n_i; floor cap L_ij≤k n_i n_j min(W_i,W_j).

Let O be all positive-price zero labels, nonempty. Assume every zero-containing true atom with nonzero features contains exactly a reciprocal antipodal pair, and every signed nonzero ray singleton. For each axis a label its two vectors v_+,v_−=−v_+/D_a with D_a=||v_+||²>0. In every such paired atom, balance gives z_−=D_a z_+. All zero-zero and zero-nonzero C equal1, hence their absolute log-gauge separation is the same positive number ℓ=log(1/t)>0. Three real log-gauge coordinates cannot have all three mutual distances exactly ℓ (sort them: outer distance sum of the two inner distances). Consequently a zero-only atom has at most TWO zero labels; an atom with any nonzero feature and a zero has exactly ONE zero label (otherwise that nonzero label and two zeros would form such a triple). This argument concerns actual selected supports, not arbitrary nonnegative factors.

For each true atom containing zero o and pair a, compress its axis contribution to u_a=√(z_+ z_−)=√D_a z_+, leaving zero coordinate z_o unchanged. Then it is a nonnegative two-coordinate factor on abstract vertices {o,a}. Zero-only factors occupy one or two abstract zero vertices. All zero-containing factors are disjointly partitioned this way, including zero-only singleton factors; no atom with nonzero pair and zero can involve another zero, axis or duplicate by hypotheses.

For every cross edge (o,a), actual L_o+,L_o− come entirely from the factors of that group. Since z_−=D_a z_+ pointwise in group, L_o−=D_a L_o+, and compressed cross moment
 K_oa=∑ z_o u_a=√D_a L_o+=√(L_o+ L_o−)>0.
For each zero-zero edge o≠o', all L_oo' come from zero-only group and remain exact. Zero diagonal L_oo is unchanged (all factors containing o retained). Axis diagonal of compressed factors is β_a=∑_{zero-containing factors on a} z_+z_−. Necessarily
 β_a≤B_a:=min{L_+−,D_a L_++,L_−−/D_a}.
All B_a>0 since K_oa>0, so β_a>0. One may replace first term by actual physical floor cap F_a=k n_+n_- min(W_+,W_-), obtaining explicit larger budget \hat B_a=min{F_a,D_a L_++,L_−−/D_a}. This bound uses original FULL row diagonal resources; no reuse of a factor across zeros is allowed. If either sign has nonorthogonal distinct neighbor, both signs do (reciprocity), and each has some positive-dot label there. Strict C>t forces actual co-contact of each such pair, which cannot occur in a zero-containing factor because the nonzero part is one axis. Thus both own diagonal inequalities are STRICT: β_a<D_a L_++, β_a<L_−−/D_a. No claim strict first floor inequality in all cases.

## 2. Exact comparison matrix and Schur resource criterion

Define H on zeros by H_oo=L_oo and H_oo'=−L_oo' for distinct zeros. Define K matrix as above, B diagonal with entries B_a (or explicit larger \hat B_a). The sign-reversed comparison matrix
 Q = [ H    −K ; −K^T   B ]
is PSD necessarily. Proof: each compressed nonnegative factor supported on a two-vertex edge {i,j} contributes diagonal terms z_i²,z_j² and cross +z_i z_j; flip ONE coordinate in that factor to obtain a PSD rank-one matrix with the same diagonal and NEGATIVE cross. Different factors need not share a common sign flip, so even a triangle in the zero graph causes no problem. Singleton factors unchanged. Sum these PSD factors for all zero-containing atoms, then add nonnegative diagonal slack B_a−β_a on each axis. This is exactly Q because every zero-containing factor was included and its cross accounting exact. No sign change to original G or full L is asserted.

Since all B_a>0, Schur complement gives equivalent necessary inequality
 H − K B^{-1} K^T ⪰ 0.
More precisely the same inequality with β in place of B holds directly, and when β_a<B_a the global Schur remainder is bounded BELOW in PSD order by ∑_a (1/β_a−1/B_a) K_a K_a^T. In particular for one zero it is strictly positive whenever at least one axis has β_a<B_a. This is substantially stronger than applying 2×2 Cauchy separately to every zero-axis pair: those double-spend the same own resources. For one zero direct scalar form is ∑ K_oa²/B_a≤L_oo, exactly disjoint-group Cauchy.

Conversely Q⪰0 is SUFFICIENT for the compressed abstract zero-containing factor allocation with exactly prescribed zero diagonals, zero-zero and zero-axis crosses, and axis diagonal budgets ≤B_a. To show this, treat Q as real symmetric Z-matrix (all off-diagonals nonpositive). In each connected component of graph of strict negative entries, choose positive scaling u such that Qu≥0. Existence: if isolated choose u=1, since its own diagonal PSD≥0. Otherwise take γ≥max diagonal, then γI−Q is symmetric nonnegative irreducible. Perron–Frobenius gives strictly positive eigenvector u for largest eigenvalue (spectral radius). The corresponding Q eigenvalue is its smallest λ≥0 by PSD, so Qu=λu≥0. Assemble component scalings. For each edge of positive magnitude c=−Q_ij define nonnegative factor on that edge with values √(c u_j/u_i), √(c u_i/u_j). Product exactly c. Sum of own diagonal spends at i is ∑_{j≠i}c_ij u_j/u_i≤Q_ii by Qu≥0. Add leftover singleton factors at zeros only (axis residual budget can remain unused). Thus prescribed moments and resource caps all satisfied. Lifting each zero-axis factor uses z_+=u_a/√D_a, z_−=√D_a u_a, and zero coordinate unchanged, recovering precisely both L_o± by their known ratio, all own and pair spends within budgets, nonzero vector balance. The lifted supports have consistent true pair gauge separations: zero-axis pair equal gauges on its antipodes, zero distance ℓ; zero-zero edge distance ℓ. This is an abstract partial moment allocation with correct zero-containing support geometry, not a claim a globally normalized full optimal law exists or that remaining nonzero-only moments/source conditions can be filled. All other moments and physical normalization remain outside sufficiency. The comparison matrix is a genuine exact characterization of this local sublaw budget feasibility.

## 3. Literal normalized price formula (all zero sides)

Pair-only balance of #1599 implies every reciprocal axis lies wholly on one strict side of each zero. Fix singleton axes and rank2,m≥3; the previous exact interval overlap theorem forces reciprocal pair unequal W and excludes axes between distinct zero prices (otherwise n and π balance would force W tied). Hence partition axes A above ALL zeros and B below ALL zeros. (If one zero separation automatic; if general rank without overlap assume this global separation explicitly.) Write w_o=W_o, and use d_i=min(n_i,k)/k as before.

For a above, balance n_-=D_a n_+, so
 D_a L_++ = k n_+n_- W_+ d_+,   L_−−/D_a = k n_+n_- W_- d_-.
The own minimum is automatically ≤floor cap (d_i≤1), giving explicit budget
 \hat B_a=k n_+ n_- b_a, b_a=min(W_+ d_+,W_- d_-)>0.
For all zeros, L_o±=(k/t)n_± π_o, so K_oa=(k/t)√(n_+ n_-) π_o. Every axis in rank2,m≥3 has a nonorthogonal distinct neighbor, hence actual β_a<\hat B_a by strict own spend in §1. For a below, π_-=D_a π_+, and analogous formulas in variables g=π, w=1/W are
 \hat B_a=k π_+ π_- b_a, b_a=min(d_+/W_+,d_-/W_-)>0,
 K_oa=(k/t)√(π_+ π_-) n_o,
again strict β_a<\hat B_a. Here exact transformed floor identity n_+n_-min(W_+,W_-)=π_+π_-min(1/W_+,1/W_-) ensures same simplification.

Define A0=∑_{a above}1/b_a, B0=∑_{a below}1/b_a (empty side contribution0). Then
 K \hat B^{-1}K^T=(k/t²)(A0 π_O π_O^T+B0 n_O n_O^T).
For zero o, L_oo=k n_o² W_o d_o; for distinct zeros C=1>t gives L_oo'=(k/t)n_on_o' min(W_o,W_o'). Divide Schur inequality by k and congruence diag(n_o^{-1}) to obtain the EXPLICIT rank-two correction:
 S = diag(W_o d_o) − (1/t) [offdiag min(W_o,W_o')] − (1/t²)(A0 W W^T+B0 11^T) ⪰0.
The offdiag matrix has ZERO diagonal. No assumption all zero branches full. All coefficients literal original branch/price caps; A0 and B0 contain reciprocal-axis own Schmidt deficiencies, not just counts. The strict slack comparison of §2 holds on span of nonempty-side columns W and/or 1: in these normalized coordinates, S dominates a strictly positive rank-one form along each such column (since every β_a<\hat B_a). Hence if one zero, or if two zeros of distinct W and both sides occupied, S is strictly positive definite. More generally nullspace of S must be orthogonal to W whenever above side occupied, and orthogonal to 1 whenever below occupied. This is a stronger conclusion than bare semidefinite relaxation.

For one zero, write w=W_o and d_o as above. Necessary strict inequality is
 A0 w+B0/w < t² d_o.
Expanded:
 ∑_{a above} max{w/(W_+ d_+),w/(W_- d_-)}
 + ∑_{a below} max{W_+/(w d_+),W_-/(w d_-)}
 < t² d_o.
This directly accounts the single zero's diagonal budget across ALL distinct axes. It is exact, finite, all t, and not a near-unit mass estimate. The left side is positive if any axis (all actual L_o± strict); all quantities finite positive. If both sides occupied, minimizing over merely hypothetical w>0 yields necessary 2√(A0 B0)<t² d_o≤t², or A0 B0<t^4 d_o²/4. No assertion w is tunable in actual row. The same local scalar inequality follows independently for any zero from S diagonal plus strict column comparison, even if multiple zeros compete for axis resources.

Actual multiple-zero comparison criterion additionally imposes off-diagonal coupling. For example with two zero labels o,p the Schur determinant requires
 (W_o d_o−(A0 W_o²+B0)/t²)(W_p d_p−(A0 W_p²+B0)/t²)
 ≥ [min(W_o,W_p)/t+(A0 W_o W_p+B0)/t²]²,
with strict > if both sides occupied and W_o≠W_p (strict actual zero order from C=1). This can reject a row even when every individual strict scalar budget passes. Any finite zero count handled simultaneously by matrix S; no cardinality-only claim. This is exact characterization of the explicit-budget zero-containing allocation, and necessary (with strict slack) for the full actual law. No claim it excludes every exact three-level row or settles unrestricted RT.

## Replay
Exact companion checks compressed moment equality and physical side-normalization, zero/axis two-factor comparison PSD identities, Schur algebra, strict scalar and two-zero coupled controls, and a synthetic budget graph with feasible individual scalar bounds but infeasible jointly. Such controls are moment-budget models only, not asserted actual global recovery instances; the theorem's full actual necessity is analytic.
## 4. Strict positive definiteness for every zero count and scalar tridiagonal evaluation
The exact actual normalized S in §3 is in fact POSITIVE DEFINITE whenever rank2,m≥3 (hence at least one nonempty axis side), for ANY finite number of positive-price zeros. Indeed S is PSD and a symmetric Z-matrix, with every off-diagonal strictly negative when at least two zeros (min(W_o,W_o')/t>0). If singular, its least eigenvalue0 has a strictly positive eigenvector by the same irreducible Perron–Frobenius argument as §2 (one-zero case immediate). But §3 strict slack forces every null vector orthogonal to the strictly positive W column if above occupied, or 1 column if below occupied. A strictly positive vector cannot satisfy either. Contradiction. Thus strict determinant/positive pivots hold without needing both sides or dimension≤2. This strengthens §3's earlier explicit special cases.

There is an exact scalar O(z) test for abstract PSD comparison and actual strict gate, where z=|O|. Sort zeros W_1<...<W_z (strict since every zero-zero pair C=1>t); let W_0=0, Δ_i=W_i−W_{i−1}>0, q_i=W_i(1+t d_i)>0, α=A0/t, β=B0/t. Multiply S by t:
 tS = diag(q_i) − K_min − α W W^T − β 11^T,
(K_min)_{ij}=min(W_i,W_j) with its full diagonal. Let D be lower bidiagonal first-difference matrix D_ii=1,D_{i,i−1}=−1 (i>1), invertible unit determinant. Then D K_min D^T=diag(Δ_i), D W=Δ, D 1=e_1. Consequently
 D(tS)D^T = J − α ΔΔ^T,
 where J symmetric tridiagonal with diag j_1=q_1−Δ_1−β, j_i=q_i+q_{i−1}−Δ_i for i>1, offdiag J_{i,i+1}=−q_i. This is a literal exact reduction, not an approximate covariance model. If α>0 and S⪰0, necessarily J ≻0: J⪰0 and, if singular, irreducible Z-matrix least-eigenvector strictly positive has positive dot with Δ, contradicting J−αΔΔ^T⪰0. For z=1 same conclusion Δ_1>0. Therefore for α>0 abstract feasibility equivalently J ≻0 AND α Δ^T J^{-1}Δ≤1 (positive definite iff <1), by congruence J^{-1/2} and the sole eigenvalue of rank-one correction. If α=0 abstract feasibility equivalently J⪰0; actual strict S in all cases implies J ≻0. For actual row with α>0 strict inequality always holds.

Tridiagonal positive definiteness is exact scalar LDL recurrence: p_1=j_1, p_i=j_i−q_{i−1}²/p_{i−1} (i>1), all p_i>0 necessarily and sufficiently. No division by zero if preceding pivot positive; failed pivot rejects positive definiteness. Solve J x=Δ by forward elimination y_1=Δ_1, y_i=Δ_i+(q_{i−1}/p_{i−1})y_{i−1}; then Δ^T J^{-1}Δ=∑ y_i²/p_i, because y is unit-lower-factor inverse times Δ. Hence for actual comparison one needs all p_i>0 and, if α>0, α∑ y_i²/p_i<1. If α=0 abstract PSD (not actual) may be singular: for irreducible tridiagonal PSD, every leading principal minor of order<z positive (otherwise zero extension of its null vector belongs whole kernel by PSD, and nonzero offdiag to next row forces last component zero, propagate backward). Thus same recurrence with p_i>0 for i<z and final p_z≥0 is exact PSD criterion, including z=1 where p_1≥0. If α=0 and z=1 no divisions. This yields a complete no-matrix-inverse scalar test for the abstract explicit-budget sublaw and strict actual necessary test. It does not force all candidate three-level rows to fail; it identifies precisely their extra joint zero resource restriction beyond pairwise price gaps.

## 5. Sharp two-zero two-side aggregate bound, and arbitrary zero-count estimates
Assume both sides occupied (A0,B0>0), put p=√(A0 B0)>0. For actual row with at least two distinct zeros pick W_i<W_j and r=√(W_j/W_i)>1, μ=√(W_i W_j)>0, u=A0 μ,v=B0/μ (so uv=p²). By congruence of strict positive definite S principal block with diag(W_i^{-1/2},W_j^{-1/2}), its diagonal entries are
 d_i−(u/r+v r)/t²,   d_j−(u r+v/r)/t²,
and offdiagonal is −1/(t r)−(u+v)/t². Testing (1,1), using d_i+d_j≤2 and u+v≥2p gives
 0 < d_i+d_j−2/(t r)−(u+v)(r+1/r+2)/t²
    ≤2−2/(t r)−2p(r+1/r+2)/t².
Hence necessarily r>1/t and
 p < t² (r−1/t)/(r+1)² ≤ t³/[4(t+1)].
The last maximum is exact: derivative of (r−1/t)/(r+1)² equals (1+2/t−r)/(r+1)^3, positive until r*=1+2/t, negative thereafter. Equivalently the difference from max is the nonnegative square t² (r−r*)²/[4(1+1/t)(r+1)^2] (direct expansion after putting c=1/t). Thus any actual ≥2-zero row with both sides occupied has
 A0 B0 < t^6/[16(t+1)^2],
a substantial improvement over the one-zero necessary t^4/4. This constant is SHARP for the abstract explicit-budget two-zero price feasibility problem when both zero own fractions can be chosen1: choose μ=√(B0/A0), W_i=μ/r*, W_j=μ r*. Then u=v=p and normalized S has equal diagonal, equal negative off-diagonal; at p=t³/[4(t+1)] its smaller eigenvalue exactly zero and larger strictly positive (off magnitude positive). For every 0<p below that value the smaller eigenvalue positive by displayed linear formula, larger positive as well. For any p above it no two-zero price pair can pass PSD by non-strict version of the bound. Sharpness is only in abstract positive price/coefficient feasibility allowing chosen A0,B0, not a physical full row realization or claim the actual rank2 no-lock class attains boundary. Actual strict result always excludes equality.

For arbitrary zero count z≥1, normalized S with congruence by diag(W_i^{-1/2}) tested on all-ones gives
 0 < ∑ d_i − (2/t)∑_{i<j}√(W_i/W_j) − [A0(∑√W_i)^2+B0(∑1/√W_i)^2]/t²
    ≤ z − 2p H/t²,
 H=(∑√W_i)(∑1/√W_i)≥z².
Thus p<t²/(2z), uniformly without any bound on normalized-price spread. More precisely zero pair actual price inequality W_{i+1}/W_i≥1/t² (d_i≤1, C=1), so √(W_j/W_i)≥t^{-(j−i)} for j>i. The function x+1/x is increasing for x≥1, so H≥H_z(t)=(∑_{i=0}^{z−1}t^i)(∑_{i=0}^{z−1} t^{-i}) by expanding both sums into pair terms. This gives p<t² z/[2H_z(t)]. Independently the strict one-zero bounds require every W_o strictly between the positive roots L<U of A0 W²−t² W+B0=0 (since actual d_o≤1); if discriminant ≤0 impossible. Then U/L>W_z/W_1≥t^{-2(z−1)} for z≥2 (for z=1, U/L>1). Since A0 B0=t^4 (U/L)/(1+U/L)^2, and x/(1+x)^2 decreasing on x≥1 (strict for x>1), obtain additional exact bound
 A0 B0 < t^4 t^{2(z−1)}/(1+t^{2(z−1)})².
These are simultaneous actual necessary conditions, and upper bounds on zero count from side coefficients if both sides nonempty. Neither assumes side weights bounded independently of the row. They do not exclude all three-level rows because A0 B0 can be arbitrarily small in the abstract budget model by separating axis prices across the zero block. For one side empty p=0 the sharp two-side bounds impose no restriction; full strict matrix and LDL criterion still apply.
## 6. Sharp arbitrary-zero-count two-side aggregate theorem (full abstract price optimization)
The exact sharp threshold for EVERY finite zero count z≥1 is
 p_z(t)= t² / [2 Σ_{j=0}^{z−1}(1+2/t)^j].
For both sides occupied, every actual row in §3 necessarily has √(A0 B0)<p_z(t). The bound is sharp in the ABSTRACT zero-containing budget feasibility problem when zero own fractions may be chosen1 and prices chosen freely; it is not existence of a full physical rank2 CP-gap row. This improves §5 for arbitrary z and exactly recovers its two-zero constant (and one-zero t²/2). The proof uses a globally convex all-ones test, not numerical optimization, not an extrapolation of two-zero principal inequalities.

Set p=√(A0 B0)>0. Normalize S by congruence diag(W_i^{-1/2}) and put a_i=√(√(A0/B0) W_i)>0, s_i=log a_i, sorted s_1<...<s_z. The resulting matrix is diag(d_i+1/t)−M_p(s), where
 (M_p)_{ij}= t^{-1} exp(−|s_i−s_j|)+(p/t²)[exp(s_i+s_j)+exp(−s_i−s_j)]
INCLUDING its diagonal. Here the first term's diagonal is 1/t, canceling the added diagonal; rank-two term on diagonal equals (A0 W_i+B0/W_i)/t² exactly. Every M_p entry strictly positive. Since d_i≤1, a necessary PSD condition is 1^T M_p(s) 1 ≤ z(1+1/t), and actual strict S requires strict < (even if d_i=1). On the closed ordered chamber s_1≤...≤s_z, the function F_p(s)=1^T M_p(s)1 is convex, being a positive sum of exponentials of affine functions (replace absolute differences by s_j−s_i for i<j, diagonal constant). It is STRICTLY convex for
