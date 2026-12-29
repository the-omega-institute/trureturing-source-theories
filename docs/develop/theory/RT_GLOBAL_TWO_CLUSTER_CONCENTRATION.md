# RT global two-orthogonal-cluster rigidity and four-extreme mass concentration in the near-isotropy singular limit

Dec 30 2026. The actual finite row reduction and literal active moments are #1599 and #1610; universal planar residual arity #1632, adjacent geometry #1637, equal-radius analytic exclusion #1640, normalized near-isotropy degeneration #1642, physical collapsing-sector moment theorem and global effective-support escape #1648. This new result replaces the previous merely ADJACENT gap degeneration by uniform ALL-PAIR angular collapse, including arbitrarily growing axis counts, then obtains global four-extreme physical mass concentration from all close-pair moments. The regime with diverging normalized-price spread remains open.

## 1. Statement

Consider any hypothetical sequence of genuine finite reciprocal rank-two optimal recovery rows on their positive-price supports with 0<t_n<1, δ_n=1−t_n, C_ij=√(M_ij M_ji)≥t_n, G=C−J PSD rank two, no bidirectionally active distinct pair, and every nonzero feature w_i having reciprocal antipodal partner −δ_n w_i/||w_i||². Suppose at least three distinct unoriented axes in each row and η_n=max_{i nonzero}| ||w_i||²/δ_n−1 |→0. The number of distinct axes, label multiplicities, branch sizes, reference dimension, and prices need not be bounded.

By #1642, t_n→1. We prove:

(i) Uniform pairwise PROJECTIVE angular separation degeneration: the maximum over ALL pairs of distinct nonzero projective axes of min(d,π/2−d), where d is their smaller modulo-π separation, tends to zero. Consequently for each row choose any anchor axis; all actual axes lie in two shrinking projective angular clusters around that anchor and its perpendicular. All signed nonzero labels partition four shrinking oriented clusters (both signs of both axes). This holds even with arbitrarily growing axis counts, excluding dense directional escape.

(ii) Each oriented cluster S has a unique minimum-W and maximum-W label, where W_i=π_i/n_i. Write N_S=Σ_{i∈S}n_i, P_S=Σ_{i∈S}π_i. There is a common κ_n→0 such that for every cluster S and for EITHER orthogonal oriented cluster T,
 N_S−n_{min W,S} ≤ κ_n N_T,
 P_S−π_{max W,S} ≤ κ_n P_T.
Thus all branch size mass concentrates on at most four cluster-minimum normalized-price labels and all raw price mass on at most four cluster-maximum normalized-price labels, independent of multiplicities.

(iii) For actual nonzero total masses N_tot,P_tot and maxima n_max,π_max,
 (1−κ_n)N_tot≤4 n_max,  (1−κ_n)P_tot≤4 π_max.
In particular effective support ratios are bounded by 4+o(1), while #1648 requires their products with the normalized-price spread R=W_max/W_min to diverge. Therefore R→∞ for EVERY hypothetical near-equality sequence. Neither unbounded axis count nor unbounded effective support can provide an alternative escape. These are necessary conditions only; no actual near-equality sequence or full RT solution is claimed.

## 2. Exact classification of ordered four-feature unit additive Gram limits

This is an elementary rank-two lemma. Let four unit planar vectors u_1,u_2,u_3,u_4 (not necessarily distinct, may be antipodes, even may have rank one) have normalized gains ℓ_ij=1+u_i·u_j for distinct labels. Suppose additive ordered triangle relations ℓ_ik=ℓ_ij+ℓ_jk for i<j<k, with consecutive increments
 p=ℓ_12, q=ℓ_23, r=ℓ_34 in [0,1].
Then the ONLY possibilities for their three increments are
 (p,q,r)=(1,0,1) or (0,1,0).
In the first pattern the endpoint unit vectors coincide, the two intermediates are opposite and orthogonal to the endpoint, and no other two vectors coincide. In the second the two consecutive pairs 1,2 and 3,4 are antipodal and their axes orthogonal. In particular all offdiagonal unit dot products are in {−1,0,1}.

Proof. Define D(a,b) as the determinant of the 3×3 unit Gram with offdiagonals a−1,b−1,a+b−1:
 D(a,b)=2(a²b−2a²+ab²−4ab+4a−2b²+4b−2).
All 3×3 Gram determinants vanish because the vectors lie in a plane, including degenerate ranks. For the four ordered labels these include D(p,q)=0, D(q,r)=0, D(p+q,r)=0, D(p,q+r)=0. Exact polynomial identities give
 D(p+q,r)−D(q,r)=2p(r−2)(p+2q+r−2),
 D(p,q)−D(q,r)=2(p−r)(q−2)(p+q+r−2).
If p,r>0, r−2≠0, hence p+2q+r=2. If q>0, q−2≠0 and p+q+r−2=−q≠0, so p=r=1−q. Substituting gives D(1−q,q)=−2q(q−1)=0. This is impossible with q>0 and p=1−q>0; the q=1 boundary would have p=0. Hence q=0, p+r=2, and p,r≤1 imply p=r=1.

If p=0, u_2=−u_1 (unit vectors with dot −1). Their dot-sum against u_3 is zero; additivity gives G_13+G_23=2(q−1)=0 ⇒ q=1. Their dot-sum against u_4 then gives G_14+G_24=2r=0 ⇒ r=0. The case r=0 is identical by reversing the order, yielding p=0,q=1. This covers all zero increments, including endpoints or intermediates becoming coincident or antipodal at limits. There is no division by a zero gain or positive rank assumption. The claimed vector geometry follows by reading the two explicit Gram matrices; equality dot ±1 for unit vectors means coincidence or antipodality.

## 3. Uniform all-pair angular degeneration (no axis-count bound)

Suppose uniform assertion (i) fails. On an infinite subsequence select two actual projective axes whose smaller separation is bounded away from both zero and π/2, and select the oriented signs with mutually acute angle γ_n. Pass to a subsequence with γ_n→γ∈(0,π/2). Choose any actual labels on these rays. Positive dot gives C_ab>1>t, so literal active route moment forces genuine co-contact of these labels. They are nonparallel and nonorthogonal; no paired axis can occur in that atom by #1599, even if the full row has copies. The planar residual arity theorem #1632 leaves three or four distinct nonzero rays, or the special duplicate block with four labels on three rays. The duplicate block has only one positive-dot pair, consisting of identical same-ray copies (#1619); hence cannot contain this selected positive distinct-axis pair. Thus after discarding zero features, the selected atom has three or four distinct nonzero rays, even with growing multiplicities. Choose one such actual atom for each selected pair and pass to a subsequence of fixed size (3 or4) and fixed selected positions in the internal gauge order, normalizing orientation. These are finitely many choices, regardless of the total number of labels.

Actual normalized vectors v=w/√δ have norms tending uniformly to one by η→0. Rotate the selected first feature to angle zero and extract a subsequence of the finitely many selected directions on the compact circle. The limits are unit planar vectors, even when some coalesce. The exact normalized ordered identity
 ℓ_ac=ℓ_ab+ℓ_bc+(δ/t)ℓ_ab ℓ_bc,    ℓ_ij=(C_ij−t)/δ=1+v_i·v_j,
holds before taking the limit by literal ordered triangles. Since t→1 and ℓ bounded, the selected limit gains are additive in their fixed internal gauge order. Every consecutive nonzero pair of the selected atom has strictly negative dot by #1637's positive-balance cut argument (this part of that theorem applies to all residual three/four-ray or duplicate atoms, not only angular adjacency). Hence each limiting consecutive increment is in [0,1], including floor/equal gauge boundaries.

If the selected atom has four distinct rays, Section 2 applies to the limit and forces every unit dot to be −1,0,1. This contradicts the chosen selected pair's limit dot cosγ∈(0,1).

If it has three distinct rays, the selected positive-dot pair cannot occupy consecutive gauge positions by the negative-adjacent property; thus they are the two endpoints. Their actual positive-weight balance requires the third feature to lie strictly in the opposite open angular cone between the selected rays' antipodes (positive combination of two independent selected vectors). With a at angle zero and b at angle γ, the limiting third unit vector has angle π+s with s∈[0,γ], even if coefficients vanish in the limit. Normalized additive gains would give
 1+cosγ = ℓ_ab = ℓ_ax+ℓ_xb = 2−cos s−cos(γ−s).
But cos s+cos(γ−s)=2cos(γ/2)cos(s−γ/2)≥2cos²(γ/2)=1+cosγ, since |s−γ/2|≤γ/2≤π/4 and cosine decreases with absolute angle on this interval. Therefore the right-hand side is ≤1−cosγ<1+cosγ, contradiction. This uses the actual positive-cone geometry before taking the limit, not preservation of nonzero product weights in a limit.

Every possible selected pair sequence with a non-endpoint separation limit is impossible. Consequently the maximum of min(d,π/2−d) over all actual projective axis pairs tends to zero (if not, choose an offending pair and the preceding subsequence argument). Choose any anchor projective ray in each row. With ε_n this maximum, every projective axis lies within ε_n of the anchor axis or its perpendicular. For large n these angular arcs are disjoint; their oriented lifts yield four disjoint oriented clusters. Both projective clusters are nonempty: otherwise all axes would lie in a single projective arc of length at most 2ε_n<π/2, excluded by #1637's arbitrary-axis sector theorem for ≥3 distinct axes. By #1648's no-isolated-axis theorem, both clusters contain at least two distinct actual axes for all sufficiently late rows (if one singleton, its incident projective gaps approach π/2 on both sides because all other axes lie in the orthogonal cluster). This last fact is not needed for the mass concentration if one cluster were singleton, but clarifies the angular structure. No prior assumption of bounded m or two clusters is used.

## 4. Every coalescing positive pair (including copies) has the endpoint moment geometry

Consider ANY two selected actual nonzero labels in one oriented cluster, for all sufficiently late rows, with angular separation tending uniformly to zero. They have positive dot, so C_ab>1 and actual co-contact forces L_ab>0 and strict distinct normalized prices. If their rays are distinct, they are nonparallel/nonorthogonal and the preceding residual classification applies; a duplicate block cannot contain them as its positive pair. If their ray is identical, they are actual same-sign copies and their pair has C_ab=1+||w_a||²>1. The exact duplicate co-contact lemma #1619 applies directly: all other co-supported labels have equal midpoint gauge relative to the two duplicate endpoints; positive balance forces their common dot to the duplicate ray strictly negative; the affine-line and mutual floor condition allows exactly two such other labels on two distinct axes, since a single antipodal companion or a paired axis is impossible. The atom has exactly four nonzero labels d,x,y,d, the intermediate mutual coefficient at floor t, and both endpoint-intermediate coefficients strictly above t and below 1. It has no additional zero feature. Both intermediate normalized prices are strictly between those of the duplicates (they may tie with one another). No middle active saturation will be used.

For a distinct-ray selected pair, a three-ray atom along an infinite subsequence is impossible by the preceding three-ray cone argument, now at γ→0: the third direction tends exactly opposite the common endpoint direction. Additive gains would imply ℓ_ab=2 and ℓ_ax+ℓ_xb=0. Thus all such selected pair contacts are four distinct nonzero rays eventually. The normalized four-unit additive classification applies after any subsequence of these atoms: the selected labels tend to the same unit direction, so their limit dot is 1 and only pattern (1,0,1) is possible, with these two labels necessarily the first and fourth gauge positions (the only coincident pair in that pattern). Hence selected positive pairs are the actual two endpoint labels eventually, not just adjacent angular pair endpoints. For a duplicate block this is already exact at finite n, and its normalized additive limit is the same pattern. In every case the two intermediate rays converge to opposite unit directions orthogonal to the selected cluster's limit direction. The argument is UNIFORM over all actual same-oriented-cluster pairs and their actual selected atoms: otherwise choose an offending pair and atom along a subsequence, rotate its first endpoint, extract the bounded number of directions and internal positions as above, and contradict the corresponding limiting classification. Uniform relative norms and uniform cluster widths ensure the exact same arguments even when label count grows without bound.

It follows that all true atoms containing any such selected pair have, for sufficiently late rows, exactly four nonzero labels, selected endpoints with strictly ordered actual W_a>W_b, and one intermediate label in EACH of the other two orthogonal oriented clusters, both strictly between W_a,W_b. In the distinct-ray case this follows from four strict gains and literal price order. In the duplicate case intermediate gauge equality is permitted and the just-cited exact midpoint rule gives strict endpoint betweenness. The proof does not require any active equality for the two intermediates' mutual pair (which is a floor pair in duplicate blocks).

## 5. Uniform projected balance and actual linear sector moment inequalities for these general coalescing pairs

Select the higher-price endpoint a and lower b of ANY pair within oriented cluster S. Work in coordinates e_a and a unit perpendicular oriented toward one designated orthogonal cluster T. Let x be the intermediate toward T and y toward the opposite orthogonal cluster T′; these names need not be their internal gauge order. In each true atom containing selected labels a,b the normalized horizontal coordinates of both endpoints converge to 1 uniformly, those of both intermediates converge to 0 uniformly, and the perpendicular components of x,y converge to +1,−1 uniformly. The perpendicular component λ of endpoint b tends uniformly to zero but may have either sign, including zero for copies. These statements follow from the uniform geometric limit in Section 4 and relative norm convergence, not from any assumption of equal radii at finite n.

Let c>0 be a uniform lower bound on both normalized endpoint horizontal components across all such pairs in all four clusters; choose c as their rowwise minimum (→1). Let h be the maximum absolute intermediate horizontal component across all such true atoms, and ε=h/c→0. Actual positive feature balance gives
 z_a+z_b≤ε(z_x+z_y).
If all intermediate horizontal components were zero then a positive selected endpoint product could not balance; so for nonempty selected atom families ε>0. Write α>0 and β>0 for normalized perpendicular magnitudes of x and y, respectively; they converge to 1 uniformly. Exact perpendicular balance is
 β z_y=α z_x+λ z_b.
Using |λ|→0 and z_b≤ε(z_x+z_y) yields both
 (β−|λ|ε)z_y≤(α+|λ|ε)z_x,
 (α−|λ|ε)z_x≤(β+|λ|ε)z_y.
For sufficiently late rows both denominators are positive uniformly. Let Λ be the maximum over such atoms of max(1+(α+|λ|ε)/(β−|λ|ε), 1+(β+|λ|ε)/(α−|λ|ε)); then Λ→2. Hence
 z_a+z_b≤εΛ z_x and z_a+z_b≤εΛ z_y
uniformly across all chosen pairs, atoms, all four clusters, and either orthogonal target.

Let J_T(a,b) be the union of actual intermediate labels from target T in atoms containing this selected pair. The preceding inequalities give exactly the linear moment argument of the collapsing-sector theorem: multiply by z_b and sum over actual endpoint-containing atoms, extend partial sums of nonnegative products to full L_ib; multiply by z_a and do the same for L_ai. All such pairs i,b and a,i have strict C>t and W_a>W_i>W_b, including duplicate blocks. By literal saturation,
 L_ab=(C_ab/t) k n_a π_b,
 L_ib=(C_ib/t) k n_i π_b,
 L_ai=(C_ai/t) k n_a π_i.
Cancelling the common positive kπ_b/t or k n_a/t yields n_a C_ab≤εΛ Σ_{i∈J_T}n_i C_ib and π_b C_ab≤εΛ Σ_{i∈J_T}π_i C_ai. Selected endpoint C_ab>1 and rowwide C≤1+δ(1+η), so with the common κ_n=εΛ[1+δ(1+η)]→0,
 n_a≤κ_n Σ_{i∈J_T(a,b)} n_i,
 π_b≤κ_n Σ_{i∈J_T(a,b)} π_i.
These exact inequalities hold for EVERY pair in one cluster, separately for either orthogonal target, with the same κ_n. No summation across different atom families has yet occurred.

## 6. Disjoint normalized-price intervals telescope to four-extreme concentration

Fix one oriented cluster S and one orthogonal target cluster T, and sort ALL actual labels in S by increasing normalized price W. Every pair in S has positive dot for sufficiently late rows, so C>1>t forces strict W inequality by #1610, including same-sign duplicates. Thus this is a strict total order (ties elsewhere irrelevant). Write its labels b_1,...,b_m with W_{b_1}<...<W_{b_m}. Here m is the actual number of labels in this cluster, possibly growing without bound. For each consecutive normalized-price pair indexed j=1,...,m−1 choose the higher endpoint a=b_{j+1} and lower b=b_j. The union J_T(a,b) includes only labels whose W lies STRICTLY in (W_{b_j},W_{b_{j+1}}). These open intervals are pairwise disjoint; any actual label has a fixed W, so the J_T sets across consecutive pairs are disjoint. This is exact set disjointness even with copies, varying atom counts, or W ties among intermediate labels. We do not require true atoms for different pairs to be disjoint, only the intermediate LABEL unions by strict open price intervals.

Summing the per-pair linear inequalities from Section 5 therefore gives
 Σ_{j=1}^{m−1} n_{b_{j+1}} ≤ κ_n Σ_{j=1}^{m−1} Σ_{i∈J_T} n_i ≤ κ_n N_T,
 Σ_{j=1}^{m−1} π_{b_j} ≤ κ_n Σ_{j=1}^{m−1} Σ_{i∈J_T} π_i ≤ κ_n P_T.
Thus N_S−n_{b_1}≤κ_n N_T and P_S−π_{b_m}≤κ_n P_T. If m=1 the sums are empty and the inequalities remain true; in our actual near-equal regime both projective clusters in fact contain ≥2 axes eventually. The branch mass exception is the MINIMUM normalized price and the raw price exception the MAXIMUM normalized price, not extrema of n or π themselves.

Now select as T for each S its next cluster under +π/2 oriented rotation: A+→B+→A−→B−→A+. This is a bijection of the four actual label clusters, so summing over S counts each target cluster total exactly once. Consequently
 N_tot−Σ_S n_minW,S ≤ κ_n N_tot,
 P_tot−Σ_S π_maxW,S ≤ κ_n P_tot.
For late rows κ_n<1, so (1−κ_n)N_tot≤4 n_max and (1−κ_n)P_tot≤4 π_max. This proves physical mass concentration globally without any bounded-count premise. Crucially neither the proof of uniform angular collapse nor the disjointness/mass summation used a bound on m.

The global effective-support escape theorem #1648 says R N_tot/n_max→∞ and R P_tot/π_max→∞ for any hypothetical near-equality sequence. The effective support ratios here are at most 4/(1−κ_n)→4, hence R→∞ follows for every such sequence. In particular if normalized-price spread is bounded by a fixed finite R0, there exists ε(R0)>0 such that every actual row of this reciprocal planar no-both-active class with ≥3 axes has η≥ε(R0), UNIFORM all t, angular geometries, branch dimensions, and arbitrarily growing copies/axis count. This is a stronger nonconstructive physical exclusion than #1648's bounded effective-support times R condition: no effective-support bound is now an input.

## Exact replay

Exact symbolic polynomial replay checks the unit Gram D formula and both difference factorizations, the p=1−q reduction, and both zero-increment antipodal constraints; rational grids test the resulting two patterns including boundaries. Rational half-angle angular samples check the three-ray inequality in its full acute domain. Independent arithmetic price-order and mass replay uses four interleaved label clusters (growing count), strict actual-label-like normalized prices, disjoint consecutive-price intermediate sets, and synthetic integer n,π with strong extreme mass concentration to exercise nonvacuously the exact summation implication. These are algebraic/combinatorial controls and NOT actual physical recovery row constructions. The universal unit Gram, angular compactness, and literal moment proofs above are analytic and do not infer impossibility from sampling.
