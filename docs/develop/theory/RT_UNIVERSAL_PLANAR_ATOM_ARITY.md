# RT universal planar co-contact arity and ordered radial constraints

<a id="generic-v1"></a>

Dec 30 2026. Actual protected trureturing dev 244d5975dc10422a1b634feaa513c1efe9c3ae27; protected trureturing-source-theories dev 31443d5e05ae7d8ded0db98635af225bb10002bb. Prior #1599 reciprocal sign normalization and paired-axis deletion, #1619/#1605 actual four-contact compatible exact geometry controls, #1625 full five-axis min-order obstruction and radial support, native #48006 ReciprocalPriceOrder, #48035 OrderedGaugeTriangle (actual literal true route product, duplicate midpoint), ReciprocalFloorAdjacency (actual reciprocal radial support and floor-coefficient identities). New theorem universal in the number of axes, positive-price labels, and Schmidt rank deficiency; no global RT closure claim.

## 1. Actual setting and new residual co-contact arity

Restrict a genuine finite optimal row to positive-price support. Let M≥t>0, t<1, C_ij=√(M_ij M_ji), G=C−J PSD of rank two, δ=1−t, real planar features w_i and no bidirectionally active distinct pair. Suppose every nonzero feature has a reciprocal antipodal positive-price partner w_i'=-δ w_i/||w_i||². There may be arbitrarily many distinct axes, duplicate same-sign labels and extra zero labels.

For all features x, the floor w_i'·x≥−δ yields radial support w_i·x≤||w_i||² (#1625). Every true atom has positive product balance on its support and exact absolute gauge ratio max(h_i/h_j,h_j/h_i)=C_ij/t. Within any true atom the order of W_i=π_i/n_i from largest to smallest induces weakly increasing gauges, including ties at C=t, by actual active-route saturation and reverse bounds (#1610, #48006). The ordered true triangle identity is C_ik=C_ij C_jk/t (#48035), so C_ik≥max(C_ij,C_jk); if both inner coefficients exceed t, both inequalities strict.

Consider any genuinely forced nonorthogonal cross-axis pair of labels (C>t), positive dot or strict negative dot. A true atom containing them cannot have any paired axis: the actual paired-axis lemma (#1599) forces every other co-supported feature orthogonal to a paired axis, which is impossible for the two selected independent nonorthogonal vectors (whether or not the paired axis is one selected axis). Zero features do not affect vector balance. If any signed class is duplicated inside this atom, the earlier #1619 duplicate-contact theorem applies irrespective of total copy count: the distinct gauges of two identical features force all others to have the same gauge midpoint, all mutual C=t and common negative projection on the repeated feature; in a plane there are exactly two other labels, on distinct rays. Thus such a duplicate atom has four labels on three rays, no zero label. If no signed class is duplicated, every nonzero label occupies a distinct axis.

**Claim. An atom containing a nonorthogonal cross-axis pair cannot contain five or more distinct nonzero axes.**

Suppose five such labels occur, and choose any five sorted by their actual nondecreasing gauges h1≤h2≤h3≤h4≤h5 (equivalently decreasing W, ties arbitrary). Their features w1,w2 are linearly independent because their axes differ. For j=3,4,5 the ordered gauge identity yields exactly
w1·wj=t h_j/h1−1,  w2·wj=t h_j/h2−1.
The two dot projections along independent planar vectors form an invertible linear map from the feature plane to R². Consequently w3,w4,w5 are affine in the scalar h_j, with a common affine map. Equal h values would force identical feature vectors under this injective projection, impossible for different axes. Thus h3<h4<h5 strictly, even if h1 or h2 could tie another label. Set λ=(h4−h3)/(h5−h3)∈(0,1). Exact affine interpolation gives
w4=(1−λ)w3+λ w5.

Put g=||w4||². Radial support w4·w3≤g and w4·w5≤g, together with the interpolation equality, force BOTH dots to equal g (positive convex coefficients). The vectors w3 and w5 are distinct, so with z=w5−w3≠0 we have w4·z=0 and w3=w4−λ z, w5=w4+(1−λ)z. Consequently
w3·w5=g−λ(1−λ)||z||²<g.
Hence C35<C34=C45=1+g. But these are ordered true co-contact labels, so C35=C34 C45/t>C34, since C45≥1>t. Contradiction. No use of full rank branches, equality of magnitudes, or removal of other nonzero features from a vector balance was needed: the five ordered co-supported labels already suffice.

**Second claim. A four-distinct-axis true atom has no floor pair among its four labels.**

If any pair i,j among four distinct axes has C_ij=t, their gauges are equal. For every other co-supported k the two absolute gauge ratios to k are equal, hence C_ik=C_jk and (w_i−w_j)·w_k=0. The remaining two features have distinct axes and span the plane, so w_i=w_j, contradiction. Thus all six pairs are strictly above t, and all four gauges in such an atom are distinct (equal gauges imply a floor pair). This argument applies to orthogonal pairs too, since then C=1>t.

We conclude every genuine forced nonorthogonal cross-axis contact has, after zero-feature removal, one of: three distinct nonzero rays; four distinct nonzero rays, with every internal C>t and all gauges distinct; or the earlier duplicate contact of four labels on three rays. There can be no larger residual support, for ANY number of axes. A universal local bound of three distinct rays is not claimed: prior #1605/#4206 gave 434 exact positive balanced four-gauge contact configurations with all reciprocal geometric floors (not full optimal rows), showing these local constraints alone allow four rays.

## 2. Further scale-free ordered contact invariants

### Separated determinant orientation

In a four-distinct-ray true atom let h1<h2<h3<h4 be the strict gauge order. From G_ij=t h_j/h_i−1 for i<j, a direct cross determinant expansion gives
G13 G24−G14 G23 = t (1/h1−1/h2)(h4−h3)>0.
But this cross Gram determinant in the plane equals det(w1,w2) det(w3,w4) in any fixed oriented orthonormal coordinate system. Therefore the oriented determinants of the first and last pairs have the SAME nonzero sign. If one sorts by the reverse price/gauge direction, both differences change sign simultaneously and the same condition holds. This necessary order restriction is independent of magnitudes.

### Strict radial angle monotonicity

Fix a nonzero feature u. Consider two signed rays v,w in the same open semicircle from u, in angular distance 0<α<β<π measured in the same direction. Then u·v>u·w, independent of their magnitudes. To prove it, write lengths U,V,W>0, angle difference γ=β−α. If both angles acute, radial support v·w≤V² gives W cosγ≤V, and cosβ=cosα cosγ−sinα sinγ<cosα cosγ. Thus U W cosβ<U W cosα cosγ≤U V cosα. If both angles obtuse, radial support w·v≤W² gives V cosγ≤W, and −cosα=−cosβ cosγ−sinβ sinγ<−cosβ cosγ; hence −U W cosβ≥−U V cosβ cosγ>−U V cosα. If the two angles lie on opposite sides of π/2 or one equals π/2, the strict comparison follows from their signs. Within each acute or obtuse case γ<π/2, so the radial inequalities are used with positive cosine. This proof is exact real geometry, not a numerical angle calculation.

Consequently in any ordered true triangle, the outer coefficient cannot be for an angularly farther ray on the same semicircle from either endpoint than an inner label: outer C is at least each inner C. For a four-distinct-ray atom the ordered outer C must strictly exceed both inner C in every triple because all C>t.

### Reciprocal high-gain exclusion

For either positive-dot signed pair across two distinct reciprocal axes and its global opposite pair, let x,x'>0 be the two dots. Reciprocal magnitude normalization gives xx'=δ² cos²θ<δ². They cannot both have C=1+x and C'=1+x' at least 1/t: that would give x,x'≥(1−t)/t>δ. On the other hand any true ordered triangle whose two inner coefficients are at least 1 has outer coefficient C_outer≥1/t. Define such positive coefficients as high; opposite positive pairs cannot both be high, while high propagates outward in a common ordered support. This is a global restriction across different atoms, unlike local triangle signs. The high restriction is only necessary; no sufficient physical construction asserted.

## 3. Exact arithmetic controls and scope

BigInt rational replay the companion experiments script passed: 2,400 nonvacuous strict-affine-middle radial equality cases with exact outer dot strictly smaller; 4,960 actual affine projection panels from arbitrary independent integer earlier vectors and rational gauge parameters, all fail radial middle support (as required for the sampled affine path; the separate 2,400 controls verify the nonvacuous radial-compatible algebra); 496 independent exact projection-injection controls; 1,134 exact cross determinant formula and positivity checks; 2,880 rational same-semicircle direction/magnitude panels, 1,600 satisfying both radial inequalities, all strict dot monotonic; 18,225 exact reciprocal positive pair product and high incompatibility controls. These are pure geometric/gauge arithmetic controls and not a claim of actual optimal row feasibility for sampled features.

These lemmas apply to all surviving six-or-more-axis candidates and give additional finite support restrictions, but by themselves do not settle six axes or unrestricted RT. The previous #1625 full five-axis theorem remains unchanged. A six-axis exploration using these restrictions is reported separately only if a complete exact argument or explicitly identified surviving relaxation is available.

Independent nonauthor full mathematical review PASS against actual #1619 and #1599: duplicate contact necessity, identical reciprocal magnitudes, affine projection injection and strict ordered arity bound, impossibility of a floor pair in four distinct axes, separated signed determinant, strict same-semicircle radial ordering and reciprocal high mutual exclusion. Untouched exact replay PASS: 2,400 nonvacuous radial middle, 4,960 affine panels, 496 projection-injection checks, 1,134 determinant checks, 2,880 angle panels including 1,600 valid, 18,225 high reciprocal cases. This materially constrains all higher-axis classes without claiming full six-axis or unrestricted RT.
