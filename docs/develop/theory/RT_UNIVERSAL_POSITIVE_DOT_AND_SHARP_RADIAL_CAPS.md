# Universal positive normalized dot cap; sharper arbitrary-level radius and outlier counts

Dec30 2026. Actual normalized reciprocal planar rank2 PSD no-lock positive-price ordinary CP-gap with fixed positive-price zero and pair-only zero-containing nonzero true atoms, arbitrary radial levels/copies. Uses actual #1599,#1632,#1637 true supports, #1661 reciprocal radial floor, and recent shortest reciprocal neighbor radius bound. NEW: universal positive distinct-axis dot <(2−t)/t (previous adjacent bound tends2, this tends1); finite max squared radius a<53/20 for m≥7, a<5/2 for m≥9; explicit high outlier count ≤max(1/ε,5/√ε) and much better high-ray projective spacing. All actual arbitrary levels and arbitrary copies. This subsumes previous finite radius/sparsity numerical bounds; no extra duplicate KPI, not full arbitrary-level exclusion.

## 1. Exact universal positive dot bound from real balance
Put v_i=w_i/√δ, C_ij=1+δ v_i·v_j, δ=1−t. For any distinct-axis positive-dot pair, strict route moment forces true co-contact. Actual paired-axis, duplicate, zero-pair-only restrictions exclude those atom types, leaving true 3 or4 distinct nonzero rays. In gauge order let A,B be OUTER endpoints of this support, whose C_AB≥selected C (ordered gains multiply factors ≥1), thus A·B>0. Each actual middle X is consecutive to at least one outer endpoint (because at most two middles), so at least one of A·X,B·X strictly negative, both ≥−1 by actual normalized floor. Hence their product ≤1: if signs opposite, ≤0, if both negative, ≤1. The literal ordered middle triangle t C_AB=C_AX C_XB expands EXACTLY to
 (A+B)·X=t A·B−1−δ(A·X)(B·X) ≥t A·B−1−δ.
If A·B≥(1+δ)/t=(2−t)/t, then every middle projection on A+B nonnegative while endpoint projections A·(A+B)=||A||²+A·B and B·(A+B) positive. This contradicts actual true atom positive balance Σ z_i v_i=0, since endpoint weights positive. Thus outer, hence selected, dot strictly <K=(2−t)/t. The same-ray duplicated pair has dot=D<1/t<K by actual duplicate midpoint supplier (a single index self-dot not included). Negative distinct-axis dot always ≥−1. This proof uses actual positivity before limits (no assumption all limiting weights nonzero) and handles nonouter selected pairs by actual outer gain monotonicity. No unrestricted row assumptions.

## 2. Sharper max-radius bounds from protected largest-axis isolated arc
In new shortest reciprocal neighbor proof, actual max-radius feature R=√a has acute adjacent projective gaps g± and neighbor radius p≥R cosγ by reciprocal floor. New dot cap R p cosγ<K implies cos² g±<u=K/a instead of old (1+t)/(t² a). All subsequent isolated arc, path comparability, selected shortest pair and reciprocal product≥1 arguments unchanged: if u<1/2, other m−1 projective axes in arc width ω<2arcsin√u<π/2; shortest adjacent pair γ≤ω/(m−2); choose reciprocal orientation where endpoint radius product≥1. Its actual contact has exactly one middle in opposite arc, both normalized gains ≤sin²ω<4u(1−u)=h. Thus ℓ_endpoint < 2h+(δ/t)h², but ℓ_endpoint≥1+cosγ. If u≥1/2 then a≤2K already smaller than displayed thresholds when t lower bounds used.

For m≥7, γ<π/10 ⇒ ℓ>39/20 as in preceding proof. For any fixed lower t0<t and hypothetical a≥a0, it suffices to check rational u0=(2−t0)/(t0 a0)<1/2, h0=4u0(1−u0), upper 2h0+(1−t0)h0²/t0<39/20. Both u and correction decrease with t, h increases on u<1/2, so strict contradiction uniformly. Exact bootstrap:
* protected a<20, m≥7,k≥2 ⇒ via (P) t>117/121>24/25. Set (t0,a0)=(24/25,11/4), exact upper<39/20 (small strict margin). Thus a<11/4.
* (P) t>408/419>973/1000 from a<11/4 (denominator25·15/11+4=419/11). Set (973/1000,53/20), upper<39/20. Thus a<53/20.
* If m≥9, γ<π/14 ⇒ ℓ>987/500. (P) from a<53/20 gives t>2568/2621>979/1000. Set (979/1000,5/2), exact upper<987/500. Thus a<5/2.
Companion exact rational cross-products verify all.

For general m,t and E=δ/(2t)+π²/[16(m−2)²]<1, same shortest-neighbor cosine bound proof gives
 a < 2K / (1−√E)=2(2−t)/[t(1−√E)].
Indeed x=cosω>1−2u positive, actual lower ℓ>2−π²/[8(m−2)²], upper ≤2−2x²+δ/t, so x²<E. If u≥1/2, a≤2K trivially below displayed. Therefore as m→∞ actual δ→0 gives explicit a≤2+O(m^-1/2) (limsup≤2), consistent with earlier reciprocal bulk incidence proof but independent. No existence asserted.

## 3. Much sharper outlier packing, no radial bins
Let 0<ε≤1 and H number of axes of high squared radius≥1+ε. Choose one actual high signed feature per such axis. For distinct chosen high features p,q≥√(1+ε), their signed dot magnitude≤K (strict positive cap or negative floor≤1), so projective minor angle γ obeys |cos(actual signed angle)|=cosγ≤K/(1+ε). Physical (P) for m≥7,k≥2 gives
 δ < 1/[(4m−3)(1+1/a)+4],
 K−1=2δ/t < 2/[(4m−3)(1+1/a)+3] < 1/(2m).
If m<1/ε, then H≤m<1/ε immediately. Otherwise K<1+ε/2, so
 cosγ < (1+ε/2)/(1+ε)=1−ε/[2(1+ε)]≤1−ε/4.
Since cosγ≥1−γ²/2, γ>√(ε/2). All chosen axes distinct on projective circle lengthπ, cyclic directed gaps ≥ minor gap >√(ε/2); hence H<π√(2/ε)<5/√ε (if H≤1 same trivial). Thus
 H < max(1/ε,5/√ε).
In branch m≥1/ε, stronger square-root cap H<5/√ε. This dramatically strengthens previous 4400/ε constants and conditional square-root packing, and no radial shells needed. For fixed ε as m→∞, sharper direct projective separation liminf≥arccos(1/(1+ε)), hence exact bounded count by angular packing (integer boundary depends strict finite correction). No uniform H independent ε asserted.

Actual V8 companion PASS83362 exact checks ordered triangle expansion, scalar bootstrap and projective constants. This universal cap and consequences use arbitrary levels/copies and literal source bounds, not physical realizations of arbitrary vectors. Paper-level proof and exact replay, not Lean.
