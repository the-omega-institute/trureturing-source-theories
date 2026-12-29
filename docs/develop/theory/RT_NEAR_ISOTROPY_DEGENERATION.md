# RT near-isotropy robustness without angular separation and necessary unit-threshold degeneration

Dec 30 2026. Extends the actual finite reciprocal rank-two no-both-active row reduction #1599, universal adjacent endpoint/sector/orientation theorem #1637, analytic all-axis equal-radius exclusion #1640, and source-theories PR #1641's uniform heterogeneity-gap theorem at fixed positive projective separation. This is a second robustness theorem complementary to fixed-alpha uniform-t: it removes all angular separation assumptions, at the price of keeping t bounded away from one.

## 1. Claim and scope

Assume an actual genuine finite optimal recovery row on the positive-price support with M≥t>0, t<1, C_ij=√(M_ij M_ji), G=C−J PSD rank two, δ=1−t, no bidirectionally active distinct pair, and all nonzero features w_i having reciprocal antipodal partner −δ w_i/||w_i||². Let at least three distinct unoriented axes be present, with arbitrary finite same-sign multiplicities and branch ranks. Set η=max_{i nonzero}| ||w_i||²/δ−1 |.

For every fixed τ∈(0,1), there exists ε(τ)>0 such that η≥ε(τ) for all such actual rows with 0<t≤1−τ. No projective angular separation lower bound is assumed, no bound on the number of axes or labels, and t is allowed arbitrarily close to zero.

In fact in any hypothetical sequence of such actual rows with η→0, the thresholds must converge to one, minimum projective angular gap must converge to zero, and every oriented adjacent angular gap becomes uniformly close to either zero or π/2. With a fixed finite axis count, this forces the projective axes after subsequence and rotation to cluster at two orthogonal projective directions. This describes necessary degeneration only: it neither supplies an actual near-equal sequence nor closes the remaining t→1 clustering regime.

## 2. An adjacent collapse at interior thresholds is impossible

Suppose a sequence has η_n→0 and t_n→t_0∈(0,1). From source-theories PR #1641's fixed-positive-projective-separation uniform-t theorem, the minimum separation must tend to zero: otherwise some subsequence has minimum separation≥α>0 and contradicts that theorem. For a finite projective axis set the minimum separation equals its smallest cyclic projective gap. Pick one such adjacent oriented pair in each row, of angle γ_n→0. By #1637 all adjacent oriented gaps in any actual row with ≥3 axes are strictly acute; in particular the chosen adjacent pair forces an actual true atom whose nonzero residual has exactly four distinct signed rays, even if the total row carries arbitrary duplicate classes. This property applies before choosing limits and does not require a uniform lower bound on that angle. The atom's normalized geometric order is a,x,y,b or reversal, with angular coordinates after rotating a to zero:
 θ_a=0, θ_b=γ_n, θ_x=π−s_n, θ_y=π+γ_n+r_n,
 0<s_n,r_n<π/2, π/2<γ_n+s_n+r_n<π.
Its ordered gain identities are invariant under reversal (no price reversal is assumed).

Pass to a subsequence with s_n→s and r_n→r in [0,π/2]; then s+r∈[π/2,π]. Normalized features w_i/√δ_n tend to unit directions because η_n→0, including the four selected features separately even when their axes coalesce in the limit. Since t_0∈(0,1), δ_0>0 and the unscaled C converge. At the limit the endpoint vectors a and b coincide. Denote
 A=C_ax=C_xb=1−δ_0 cos s,
 B=C_ay=C_yb=1−δ_0 cos r,
 E=C_xy=1+δ_0 cos(s+r).
The actual cross floors imply A,B,E≥t_0>0. Two exact actual ordered triangle identities, applied before passage to limit, yield
 t_0 A=E B,   t_0 B=A E.
Multiplying and cancelling A B>0 gives t_0²=E², hence E=t_0. Since δ_0>0, this means cos(s+r)=−1, so s+r=π and s=r=π/2. Then A=B=1. The ordered endpoint identity at the limit is
 t_0² C_ab=A E B=t_0.
But the coincident endpoint vectors have norm √δ_0, so C_ab=1+δ_0=2−t_0. Cancelling t_0>0 gives t_0(2−t_0)=1, equivalently (1−t_0)²=0, contradiction to t_0<1.

Thus an interior-threshold limit is impossible for any near-equal sequence, regardless of angular separation, copies or number of axes. The limiting atom is used only for the exact identities; no claim of a feasible limiting physical row.

## 3. Threshold zero is impossible even with collapsing axes

Suppose now η_n→0 and t_n→0. As before the minimum projective gap tends to zero by source-theories PR #1641's fixed-positive-separation theorem, and the chosen actual adjacent four-distinct-ray atom has the same angle format. Pass to limits γ_n→0, s_n→s,r_n→r in [0,π/2] with s+r∈[π/2,π]. The normalized magnitudes tend to one and δ_n→1. Hence the limiting coefficients are
 A=C_ax=C_xb=1−cos s,
 B=C_ay=C_yb=1−cos r,
 E=C_xy=1+cos(s+r).
All are nonnegative. The two actual ordered triangles t_n C_xb=C_xy C_yb and t_n C_ay=C_ax C_xy give in the limit EB=AE=0. If E>0 then A=B=0, forcing s=r=0; this contradicts s+r≥π/2. Therefore E=0, so s+r=π and s=r=π/2, A=B=1.

Even though the limiting E is zero, every prelimit actual C_xy,n≥t_n>0. The exact ordered product before passage to limit gives
 t_n² C_ab,n=C_ax,n C_xy,n C_yb,n ≥ t_n C_ax,n C_yb,n,
since both outer factors positive by actual floors. Divide by t_n>0:
 t_n C_ab,n ≥ C_ax,n C_yb,n.
The left tends to zero (C_ab,n bounded; indeed tends to 2), whereas the right tends to A B=1. Contradiction. This handles the zero-threshold singular boundary without dividing by a zero limiting coefficient.

Combining Sections 2 and 3, if the asserted uniform ε(τ)>0 failed, select a sequence η_n→0 with t_n≤1−τ and a convergent subsequence of thresholds in [0,1−τ]. The limit would be either zero or interior, both impossible. This proves the claim. It follows furthermore that in any possible near-equal sequence of actual rows (with no τ bound), t_n→1: otherwise some subsequence is uniformly bounded away from one and contradicts this theorem.

## 4. Necessary adjacent-gap degeneration at threshold one

Now suppose a hypothetical actual sequence has η_n→0; we just proved t_n→1. Choose ANY adjacent oriented ray pair in each row, not necessarily smallest. Every such gap γ_n∈(0,π/2) with actual forced four-distinct residual as above. If a subsequence of these angles converges to γ∈[0,π/2], extract s_n→s,r_n→r in [0,π/2] with π/2≤γ+s+r≤π. Normalize actual coefficients
 ℓ_ij,n=(C_ij,n−t_n)/(1−t_n)=1+v_i,n·v_j,n,
 v_i,n=w_i/√(1−t_n).
The normalized unit directions converge, so the ℓ limits exist even though the ordinary C all tend to one. The exact actual ordered identity
 ℓ_ac,n=ℓ_ab,n+ℓ_bc,n+((1−t_n)/t_n)ℓ_ab,n ℓ_bc,n
gives exact additive triangle and endpoint identities in the limit.

As in the fixed-separation theorem, additive comparisons imply s=r even at the closed angle endpoints: if s<r then ℓ_ax=1−cos s<1−cos r=ℓ_yb, whereas ℓ_ay=1−cos(γ+r)>1−cos(γ+s)=ℓ_xb, contradicting ℓ_ay−ℓ_xb=ℓ_ax−ℓ_yb. Angles are all in [0,π], so both strict cosine comparisons are valid including endpoints. The reverse inequality similarly fails.

Set p=1−cos s∈[0,1] and q=1+cos(γ+2s). Symmetry gives reflection-even and reflection-odd rank-at-most-one normalized Gram coordinate blocks, EVEN IF endpoint axes or intermediates coincide or become antipodal at the closed boundary: all even vector sums lie on the same reflection axis and all odd vector differences on its perpendicular. Exact rank one is not needed for zero determinant. Additive identities give ℓ_ax=ℓ_yb=p, ℓ_ay=ℓ_xb=p+q, ℓ_ab=2p+q. The determinants vanish:
 E'=(2p+q)q−(2p+q−2)²=0,
 O'=(2−2p−q)(2−q)−q²=0.
Their sum is −4p(p−1), so p=0 or p=1. If p=0 then s=r=0 and the limiting middle separation ≥π/2 forces γ≥π/2, hence γ=π/2. If p=1 then s=r=π/2 and γ+2s≤π forces γ=0. Therefore every possible limit of any chosen adjacent oriented gap is zero or π/2.

In particular max_i min(γ_i,π/2−γ_i)→0 along any such actual near-equal sequence: otherwise select a subsequence of actual adjacent gaps bounded away from both endpoints and take a convergent subsequence, contradiction. Separately the minimum gap tends to zero by the fixed-positive-separation theorem. If m stays bounded, pass to a constant m subsequence and rotate, label the increasing projective directions; after extracting angle limits all projective gap limits lie in {0,π/2}, and their sum is π. There are therefore exactly two π/2 gaps, with all others zero, giving two orthogonal limit projective directions (some actual distinct axes collapse to each). If m is unbounded, no such two-cluster conclusion is asserted; the uniform individual-gap degeneration still holds. These are necessary conditions only and leave the t→1 singular regime open. Combined with the fixed-alpha theorem, they identify the entire possible escaping region of near-equal reciprocal geometry.

## Evidence

Independent exact polynomial and rational replay checks the interior two-triangle cancellation and coincident-endpoint product contradiction, the threshold-zero inequality from E_n≥t_n, the normalized parity determinant boundary sum and symbolic collapse cases, and fixed-count limiting projective gap sum. These controls do not assert actual realizations of degenerate atoms; the universal results follow from exact continuity of the selected actual constraints and the stated geometry. No unrestricted RT or general unequal-radius class closure is claimed.
