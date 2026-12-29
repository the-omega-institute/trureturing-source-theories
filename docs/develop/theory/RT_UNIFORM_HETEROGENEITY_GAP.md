# RT uniform geometric stability gap away from equal reciprocal radii

Dec 30 2026. Extends the actual reciprocal rank-two row reduction #1599, literal ordered price and triangle supplier #1610/#48006/#1619/#48035, planar arity #1632, full six-axis exclusion #1634, and the adjacent-ray endpoint/sector plus equal-radius analytic all-axis closure (#1637/#1640). New result is an analytic, nonconstructive robustness theorem for genuinely unequal radii, uniform over every actual threshold t and all branch rank deficiencies.

## 1. Theorem and scope

Fix a positive projective angular separation α>0 (for ≥3 axes necessarily α≤π/3). In a genuine finite optimal recovery row on its positive-price support, assume M≥t>0, t<1, C_ij=√(M_ij M_ji), G=C−J PSD rank two, δ=1−t, no bidirectionally active distinct pair, and every nonzero feature w_i has its reciprocal antipodal partner −δ w_i/||w_i||². Let the distinct nonzero unoriented axes number m≥3, and let every pair of distinct projective axes have angular separation at least α, where projective angular separation is the smaller distance between their unoriented directions modulo π. Define its relative norm heterogeneity
  η=max_{i nonzero} | ||w_i||²/δ −1 |.
There exists ε(α)>0 such that every such actual row satisfies η≥ε(α). This lower bound is uniform over the entire interval 0<t<1, all m≥3, all arbitrary finite copy multiplicities, all positive prices, integer branch sizes, and reference dimensions. The theorem excludes a full neighborhood of the equal-radius class for each fixed positive geometric separation. The argument does not give an optimized or explicit ε(α), does not claim an α-independent bound as α→0, and does not exclude all unequal-radius rows.

## 2. Reduction of a hypothetical counterexample sequence

Suppose no such ε(α) exists. Select genuine actual rows indexed by n with η_n→0 and all hypotheses. Let p_i=||w_i||/√δ for each nonzero label in a row. Then p_i²∈[1−η,1+η], so p_i p_j≤1+η. Distinct-axis absolute cosine is at most cos α<1. Consequently
  |G_ij|≤δ(1+η)cos α,
and for sufficiently small η every distinct-axis C_ij is strictly greater than t. In particular there are no cross-axis floor pairs. The duplicate elimination argument in #1640 needs only absence of cross-axis floors, not exact equality of radii: same-sign copies force genuine co-contact; paired axes are removable but the copy axis cannot be paired with an extra same-axis label; balance forces a nonorthogonal other-axis contact and the duplicate block must have a cross-axis floor companion (#1619/#1632). Thus all nonzero signed classes are singleton labels eventually.

By the projective separation bound there are at most floor(π/α) axes (all consecutive gaps modulo π are ≥α). Pass to a subsequence of constant m, 3≤m≤floor(π/α). Rotate each row so one signed ray is at angle zero, enumerate the m increasing projective directions θ_0=0<θ_1<...<θ_{m−1}<π, and use labels 0,...,m−1 and m,...,2m−1 for their antipodes. These fixed signed classes now have single actual nonzero labels. The finite set of projective angle vectors lies in a compact closed region with all cyclic projective gaps ≥α. Pass to a further subsequence on which all angles and t converge, to angles θ_i and t_0∈[0,1]. All limit axes remain distinct and separated by α. The normalized vectors v_i=w_i/√δ have norms →1 and converge to the corresponding unit directions (including antipodes); this normalization is defined before taking the limit, even if δ→0.

By #1637 every consecutive oriented-ray gap in each actual row is strictly less than π/2 (otherwise the axes are in a forbidden closed acute projective sector). Thus each limiting adjacent gap γ lies in [α,π/2]. For each of the 2m adjacent oriented-ray pairs in each row, choose one actual forced genuine co-contact; by #1637 its nonzero residual has exactly four distinct rays a,x,y,b with angular coordinates after rotation around the first endpoint
  θ_a=0, θ_b=γ, θ_x=π−s, θ_y=π+γ+r,
where 0<s,r<π/2 and π/2<γ+s+r<π. Its strict gauge order is a,x,y,b or the reversal. Since there are finitely many signed labels and chosen supports, pass to a subsequence with all selected intermediate indices fixed for every adjacent edge. Also fix a total order of the 2m actual normalized prices W_i=π_i/n_i extending ties, by finite subsequence extraction. Every selected strict co-contact places its intermediates strictly between its two actual endpoint prices. Thus the corresponding finite order constraints persist on the fixed labels; there is NO assumption of convergent prices, and none is needed.

The angle limits preserve s,r≥α because the intermediate opposite rays are distinct from the adjacent endpoints; γ+s+r≤π−α because x,y lie on distinct projective axes and the actual angular gap γ+s+r∈(π/2,π). We may therefore use all limiting angles with γ>0, positive s,r, γ+s+r<π and s,r≤π/2. General strict co-contact ordered products t C_ac=C_ab C_bc and C_ab(output endpoints) t² = C_ax C_xy C_yb hold before the limit, regardless of which of the two gauge directions occurs.

## 3. Lower boundary t_0=0 is impossible

Choose a fixed sufficiently small η so (1+η)cosα≤(1+cosα)/2<1; also take η≤1. For every distinct-axis pair,
  C_ij≥1−(1+η)cos α≥c=(1−cos α)/2>0,
and C_ij≤1+δ(1+η)≤3.
Each selected four-ray true contact consequently satisfies
  3 t² ≥ C_ab t² = C_ax C_xy C_yb ≥ c³.
This gives the explicit uniform lower threshold t≥sqrt(c³/3)>0 in this neighborhood, excluding t_0=0. No physical realization of the limiting row is claimed.

## 4. Interior limiting thresholds 0<t_0<1

At any interior limit, all limiting nonzero feature norms equal sqrt(1−t_0), every distinct-axis C is STRICTLY above t_0 because |cos θ|≤cos α<1, and all selected ordered gain identities survive by ordinary finite continuity (no price limits required).

The angular offsets in each limiting selected atom must agree, s=r. A direct equality-of-order proof, also valid at any limiting γ=π/2, uses two ordered route triangles:
  t_0 C_ay = C_ax C_xy,  t_0 C_xb = C_xy C_yb.
If s<r then cos s>cos r and cos(γ+s)>cos(γ+r), since all angles lie in [0,π] and strictly ordered. At equal magnitudes this gives C_ax<C_yb but C_ay>C_xb, contradicting the displayed identities with t_0,C_xy>0. The other order similarly fails. Thus the reflection symmetry and reversal-parity rank-one coordinate determinants of #1640 hold for each selected limiting contact: s=r and the two endpoint and intermediate sums/differences lie on the corresponding reflection axes. The endpoints are distinct, nonantipodal (0<γ≤π/2), so each parity rank is exactly one. Also s=r<π/2 from γ+2s≤π−α.

Write U=C_ax/t_0=C_yb/t_0 and V=C_xy/t_0. They both strictly exceed one by projective separation (no floor). The two zero determinants and ordered gains give precisely the polynomial of #1640:
  p=U−1∈(0,2),
  V=2(1−t_0)/p−t_0,
  t_0(3t_0−1)p²+(6t_0²−4t_0+2)p−4t_0(1−t_0)=0.
It has at most one root in (0,2), by the exact strictly positive difference-slope bound in #1640. Therefore all selected limiting adjacent edges have the same U,V and same C_ab=t_0 U² V, determining the same γ in (0,π/2] from its cosine, and the same s in (0,π/2) from C_ax=1−(1−t_0)cos s. All 2m gaps sum to 2π, so γ=π/m<π/2 automatically.

Consequently the limiting signed rays are a regular cyclic grid; unique s means the selected geometric intermediate x is at a fixed angular offset π−s from each first endpoint. As it is an actual fixed ray index in one selected support, that offset is an integer grid step, so every signed label must be one chosen intermediate for some adjacent edge by translation. The fixed total price order from Section 2 has a maximal label. It cannot be strictly intermediate between any two endpoint labels. This contradicts the surviving actual finite strict-order constraints. Crucially we have not asserted the limit is a full feasible recovery row; only selected finite necessary route constraints and their price order passed to the limit, which suffice.

## 5. Upper boundary t_0=1 is impossible: exact normalized additive gauge limit

At t→1 the unscaled features vanish, so we must not infer strict gain differences directly from the unscaled C limit. Instead define the exact normalized coefficient
  ℓ_ij=(C_ij−t)/δ=1+v_i·v_j,   v_i=w_i/√δ .
The ordered route identity gives an exact identity BEFORE taking the limit:
  ℓ_ac=ℓ_ab+ℓ_bc+(δ/t)ℓ_abℓ_bc.
Indeed C=t+δℓ, and expanding t C_ac=C_ab C_bc then dividing by tδ>0 yields this expression. All ℓ are bounded as the normalized norms converge to one. Hence for t_0=1 the limit satisfies exact additive triangle identities in the order a,x,y,b (or reverse; normalize geometric a first).

Choose any one limit adjacent edge. Its normalized directions are exactly unit. The two additive identities give ℓ_ay−ℓ_xb=ℓ_ax−ℓ_yb. If s<r then ℓ_ax=1−cos s<1−cos r=ℓ_yb, but ℓ_ay=1−cos(γ+r)>1−cos(γ+s)=ℓ_xb, contradiction. Reverse inequality similarly fails, so s=r. This again yields reflection geometry of the normalized features. Define p=ℓ_ax=1−cos s and q=ℓ_xy=1+cos(γ+2s). From the separation and angular gap bound, 0<α≤s<π/2, so 0<p<1. Additive identities give
  ℓ_yb=p, ℓ_ay=ℓ_xb=p+q, ℓ_ab=2p+q.
For the normalized Gram matrix of unit features, the reversal-even diagonal entries in pair coordinates are 1+cosγ=2p+q and 1+cos(γ+2s)=q; off-diagonal is (ℓ_ax−1)+(ℓ_ay−1)=2p+q−2. Reversal-odd diagonal entries are 2−2p−q and 2−q; off-diagonal is (ℓ_ax−1)−(ℓ_ay−1)=−q. Both determinants vanish by reflection geometry exactly as in #1640:
 E=(2p+q)q−(2p+q−2)²=0,
 O=(2−2p−q)(2−q)−q²=0.
Direct expansion gives E+O=−4p(p−1). Hence p=0 or p=1, contradicting 0<p<1. No assumption of a nonvanishing unscaled gain or price ratio at t=1 was made.

All limit possibilities have now contradicted necessary conditions, proving a positive uniform ε(α). This is an exact compactness proof, not an approximate finite exploration. It imposes no extra rank deficiency or price bounds. It also allows the potential actual threshold to approach either endpoint in a hypothetical sequence and rules each out by explicit algebra; the lower bound in Section 3 is quantitative, but the final uniform heterogeneity threshold remains nonconstructive.

## Replay

Exact symbolic integer-coefficient polynomial replay verifies the cleared normalized triangle scaling identity and the normalized reversal determinant sum E+O=−4p(p−1); independent rational sample replay checks those identities, strict p boundary contradiction, reciprocal separation floor bound and explicit lower-t product bound. These controls test the algebra, not the compactness theorem by finite samples. Limit necessary constraints and price order preservation are proved in Sections 2–5. No unrestricted RT, general unequal-radius class or α-independent bound is claimed.
