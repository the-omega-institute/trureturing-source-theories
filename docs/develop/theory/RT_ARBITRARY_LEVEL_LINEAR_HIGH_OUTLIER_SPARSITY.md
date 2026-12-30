# Linear high-outlier axis sparsity, arbitrary radial levels

Dec31 2026. Direct strengthening of protected #1684 `RT_GENERAL_HIGH_RADIUS_SPARSITY.md` (previous O(ε^-2) square-cell estimate). Actual ordinary CP-rank-gap positive-price rank-two PSD no-lock reciprocal recovery row with positive-price zero and all nonzero-containing zero contacts pair-only. Arbitrary radial levels, arbitrary signed-ray copies, either side or both, m≥7 actual axes. For any fixed 0<ε≤1, number of actual projective axes whose high normalized squared radius ≥1+ε is STRICTLY <4400/ε. This is a genuine uniform O(ε^-1) bound, not just same order with changed constant. No singleton or exact-level assumption. Uses actual normalized contact equations and physical min-source cap; no full arbitrary-level closure.

## 1. Retained actual suppliers and coarse physical bound
As protected #1684, actual min-W selected source over one signed representative per ray and fixed positive-price zero gives δ≤1/(2m+1), t≥14/15 from literal nonnegative source costs, and prior actual reciprocal radius cap #1661 gives maximal normalized squared radius A<20. Hence every normalized radius <√20<9/2. Every actual axis has high radius r≥1 and low 1/r, even with signed-ray copies (actual #1599), so select ONE high signed feature per outlier axis (distinct axes). If its radius=1, it is not an outlier for ε>0.

If m<160/ε the desired count is immediate. Otherwise δA≤20/(2m+1)<ε/16. This is only needed to make finite t correction small relative to ε; no limiting assumption.

## 2. Fixed-width radial shell forces linear ANGULAR spacing
Partition [1,9/2) into 28 half-open bins of width1/8. Suppose two distinct outlier axes have selected high rays in same bin, radii p,q≥√(1+ε). Let their angular minor distance γ∈(0,π], and suppose s=sin(γ/2)≤ε/50. Then z=cosγ=1−2s²>0,c=cos(γ/2)>99/100. The actual vector distance squared
 ||v_a−v_b||²=(p−q)²+4pq s²≤1/64+80ε²/2500≤1/64+80/2500<1/20.
For ANY actual nonzero feature v_x, actual normalized gain difference |ℓ_ax−ℓ_bx|=|(v_a−v_b)·v_x|<1 by Cauchy and A<20; zero difference trivial for zero feature. Selected endpoint ℓ_ab=1+pq z>1 by positive dot; strict pair forces actual true co-contact. As protected #1632/#1637, no duplicate support or reciprocal antipodal support can contain a distinct-axis positive pair; zero-containing supports are actual pair-only, so no zero label in this true atom. Its distinct nonzero rays number3 or4. Consecutive gains negative, so endpoints not consecutive; if they are nonouter in gauge order, a feature outside their interval would have gain difference at least ℓ_ab>1 from exact ordered triangle (all gains nonnegative, actual strict internal gains). Contradiction. Thus the endpoints are OUTER in true gauge order, at least one actual middle.

Put endpoints (p c,−p s),(q c,q s), writing actual middle X=(x,v), D=x²+v². Positive atom balance with both endpoint horizontal coordinates>0 forces at least one middle x<0. No angular orientation or opposite-cone exclusion needed: even a true 3-ray support satisfies this. Let P=pq,R=p+q,Δr=q−p. Literal ordered midpoint product C_AX C_XB=t C_AB gives exactly
 δ P x²+c R x+s Δr v=t P z−1+δ P s² D
by expansion with C=1+δ dot (same actual #1657 bisector equation).
Now cR>2·.99, δP|x|≤δA√20<(ε/16)(9/2)≤9/32, so cR+δP x>0. For the negative horizontal middle, δP x²+cR x<0. Rearrangement therefore yields necessary
 tP z−1 < s |Δr|·|v| ≤ (ε/50)(1/8)(9/2)=9ε/800.
But actual tPz=P(1−δ)(1−2s²)≥P−δP−2P s²≥1+ε−δA−2A s², so
 tPz−1 > ε−ε/16−40ε²/2500 ≥ (1−1/16−40/2500)ε > (23/25)ε,
contradiction 9/800<23/25. All inequalities exact. Thus same-bin outlier high rays must have sin(minor-angle/2)>ε/50.

Key improvement over protected two-dimensional fixed Euclidean ball packing: radial width need not shrink with ε. Its potentially nonzero radial difference is multiplied by s in the actual midpoint equation for an opposing horizontal middle, not an additive absolute distance error. Constant-width radial bin suffices for outerness; the exact midpoint equation forces ANGULAR separation linear in ε.

## 3. Uniform linear count
Within each of the 28 bins, if at least two selected rays, their cyclic consecutive directed angular gaps each exceed 2 arcsin(ε/50)≥ε/25 (even if a particular directed gap>π, its minor angle separation sufficient). Sum2π ⇒ bin count <50π/ε<1100/(7ε) by π<22/7. If bin has one or zero, same bound trivial. Thus total outlier axes <28·1100/(7ε)=4400/ε. This also covers m<160/ε. Select one high vector per axis, so actual duplicate copies do not affect axis count; no bound on number of copies inferred. Arbitrary levels and actual price-side geometry remain otherwise unrestricted.

Companion `experiments/rt-arbitrary-level-linear-high-outlier-sparsity/replay.js` checks all constants and exact ordered midpoint identity on fully rational algebraic controls (not actual row realization claims). Paper-level proof and exact replay, not Lean.

## 4. Stronger square-root angular packing when finite correction is smaller than outlier excess
In the large-m branch, or more directly whenever δA<ε/16, the angular threshold can be increased from ε/50 to √ε/50. Indeed s²≤ε/2500 still makes endpoint difference squared ≤1/64+80/2500<1/20, so genuine outer support. Denominator positivity also unchanged. Since p,q≥1, exact |p−q|≤pq−1=P−1 (for q≥p, pq−1−(q−p)=(p−1)(q+1)≥0; swap otherwise). Negative-horizontal middle bound now
 tPz−1 < s|p−q|√A ≤(√ε/50)·(9/2)(P−1) ≤(9/100)(P−1).
On the other hand P−1≥ε, δP<ε/16≤(P−1)/16 and 2P s²<40ε/2500≤40(P−1)/2500. Thus tPz−1>(23/25)(P−1), impossible. Angular separation in every shell >2 arcsin(√ε/50)≥√ε/25, giving actual outlier axis count <4400/√ε under δA<ε/16. In particular for m≥160/ε this stronger bound applies. The unconditional O(ε^-1) result remains because when m<160/ε and δ comparable to ε, no square-root conclusion inferred. This is a useful two-regime bound, not a universal O(ε^-1/2) claim.
