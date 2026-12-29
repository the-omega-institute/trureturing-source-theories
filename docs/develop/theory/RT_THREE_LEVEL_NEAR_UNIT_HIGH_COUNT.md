# Exact three-level near-unit residual: at most four high axes

Dec30 2026. Preregistered dec30-rt-three-level-near-unit-high-count-prereg.md. Actual protected #1730 large radius bound (a<7/3), #1724 singleton, #1684 heterogeneity a>501/500, #1676 earlier two-level near-unit resultant method, #1599/#1632/#1637 actual contact and reciprocal support, #1634 m≥7. New uniform structural exclusion for t→1 with ≥5 nonunit axes; NOT full three-level t-gap or RT. No remote.

## Statement

In the actual finite reciprocal rank-two no-lock positive-price ordinary CP-gap class with positive-price zero, pair-only zero contacts and exactly three nonzero normalized squared radii {1/a,1,a}, there exists an absolute η>0 such that if 1−t<η then number H of nonunit axes (one high ray each) is at most FOUR. In fact all pairwise high angular gaps are strictly greater than π/3 in a uniform near-unit regime. Thus any putative sequence t→1 has at least three unit axes eventually and each opposite signed singleton axis lies entirely on one zero-price side (prior result). Proof is analytic compactness, not an explicit η or total closure.

## 1. Outer atom for a closest high pair

Consider closest distinct high rays among finite high feature set when H≥2, angular gap γ∈(0,π); choose actual endpoints A,B of squared radius a. Put z=cosγ>0 when γ acute. Positive dot forces true co-contact; no paired axis or zeros (pair-only) or duplicates; planar arity three or four distinct rays. Gauge-consecutive negative gains exclude selected pair consecutive. If selected pair were nonouter in four support, a third label X beyond both in gauge order would satisfy outer gain >C_AB (strict, all coefficients >t in four-distinct support) and normalized gain difference |ℓ_AX−ℓ_BX|≥ℓ_AB. If X high, same normalized radius a gives strictly closer ANGULAR high pair to one of A,B by larger outer dot, contradicting nearest-high choice. Thus any such X has radius≤1, and gain difference bounded by 2√a sin(γ/2)=E. Whenever E<1+a z=ℓ_AB, nonouter impossible. This condition holds if z≥1/2: E²=2a(1−z)≤a<(1+a/2)². It also holds if z≥3/10 and a≤5/4, because
 (1+a z)²−E²=1−2a+4a z+a²z²≥1−(4/5)a+(9/100)a²>0.
All use exact actual normalized gains, not approximation.

## 2. No limiting acute closest high pair with these bounds

Suppose a sequence of actual rows t_j→1 has a closest high pair satisfying either of the preceding two conditions throughout. Then γ_j∈(0,arccos(3/10)] and a_j∈[501/500,7/3], so along subsequence a_j→a,z_j→z with a>1,z≥3/10. Each actual atom for the chosen high pair has it outer by Section1. A three-ray balance would put the middle in their opposite closed minor cone. Its radius ≥1/√a_j, hence endpoint dot SUM≤−(1+z_j) since endpoints radius√a_j. Therefore sum ℓ middles≤1−z_j≤7/10 and product≤(7/20)²; exact triangle total≤7/10+(δ_j/t_j)(7/20)²<1≤ℓ_AB for sufficiently large j. This also excludes either individual middle in that same opposite cone in any four support. Thus actual ordered support A,X,Y,B with four distinct rays for each sufficiently large j, no limiting assumption on atom weights.

In moving angular bisector chart use endpoints (p_j,−u_j),(p_j,u_j), where p_j²=a_j(1+z_j)/2, u_j²=a_j(1−z_j)/2 and p_j>0. Middles (x_j,v_j),(y_j,−w_j). Extract convergent feature-coordinate subsequence (all radii bounded), defining limits p,u,x,y,v,w; p>0. Exact endpoint-middle ordered triangles reduce in limit to additive identities
 1+a z=2+2p x=2+2p y,
 so x=y=(a z−1)/(2p).
If a z>1, all four actual horizontal projections strictly positive eventually, impossible positive balance without passing weights to limit. Therefore a z≤1. In particular z<1 (a>1), u>0, and x²=(a z−1)²/[2a(1+z)]≤1/(2a). Middle absolute limiting heights are ≥√(1/a−x²)≥1/√(2a)>0.

Because each actual middle lies outside opposing minor cone, positive atom balance forces their vertical signs opposite (otherwise all four in an open semicircle, as in #1724); thus v_j,w_j same sign. The exact triangle ℓ_AY−ℓ_AX≥0 yields in limit u(v+w)≥0 (horizontal x=y). Since u>0 and |v|,|w| bounded strictly away from zero, both v,w>0. The additive middle triangle at limit gives
 1+x²−v w = u(v+w).
Using lower bound v,w≥√(1/a−x²) implies necessary
 L:=1−1/a+2x² ≥ 2u√(1/a−x²)=:R.
Both L,R positive. But direct exact rational expansion after substituting x²,u² above yields
 a²(1+z)²(R²−L²)=(a+1)² z[2a−(a²+1)z].
Derivation: a²(1+z)²R²=a²(1−z²)[1+2(a+1)z−a²z²], whereas the corresponding L² numerator is [a−(a+1)z+a²z²]²; subtract and factor. Since 0<z≤1/a and a>1, bracket≥2a−(a²+1)/a=a−1/a>0. Contradiction to L≥R. This uses exact polynomial identity, no numerical root isolation or limit positive weights.

## 3. Global high-count conclusion

If no absolute η makes all pairwise high angular gaps>π/3 for δ<η, choose sequence δ_j→0 with at least one such high gap≤π/3. Select nearest-high pair; then z_j≥1/2, satisfying first case of Section1, contrary Section2. Hence such uniform η1>0 exists. For δ<η1, all cyclic high gaps (when H≥3) strictly >π/3, so H≤5. (If H≤2 already trivial.)

Suppose still any sequence δ_j→0 with H≥5. Restrict δ<η1, then H exactly5. Let five high cyclic gaps g_i>π/3, i mod5, sum2π. Every two-consecutive-gap sum <π since other three gaps>π. Average of five two-gap sums equals4π/5, so one pair of high rays has *actual minor* angular distance γ₂∈[4π/5,π). Floor gives a cos γ₂≥−1, hence a≤1/cos(π/5)<5/4 (cos(π/5)=(1+√5)/4>4/5). Closest high pair has γ≤2π/5 by average, so z≥cos(2π/5)=(√5−1)/4>3/10 (√5>11/5). This meets second case of Section1 and thus Section2 excludes the sequence. Therefore absolute η2>0 exists with H≤4 whenever δ<η2 (take also η1). Combined with m≥7 this leaves at least 3 unit axes in the near-unit unresolved regime. No claim actual examples exist.

This is a larger structural restriction than finite outlier count, applies for whole remaining radius interval, and isolates a small high-axis census in any t→1 degeneration. It does not establish all-three-level uniform t-gap: H≤4 remains unresolved. All prior exact physical identity hypotheses retained; no security or numerical-only argument.
