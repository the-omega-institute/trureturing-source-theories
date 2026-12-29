# RT no isolated collapsing cluster and global effective-support escape at bounded normalized price spread

Dec 30 2026. Uses actual reciprocal planar row reduction #1599, normalized price order #1610, adjacent four-ray endpoint and orientation #1637, equal-radius analytic closure #1640, uniform near-isotropy threshold and angular degeneration #1642, and the actual collapsing-sector moment blow-up theorem (#1643). This is a stronger global corollary of the moment inequalities; the new point is a uniformly collapsing incident edge at every ray, even when the number of axes and same-sign copies grows. No unrestricted RT or actual existence claim.

## 1. Hypotheses and statement

As in the prior result, consider a hypothetical sequence of actual genuine finite optimal recovery rows on positive-price supports, with thresholds 0<t_n<1, δ_n=1−t_n, C_ij=√(M_ij M_ji)≥t_n, G=C−J PSD rank two, every nonzero feature having its reciprocal antipodal partner −δ_n w_i/||w_i||², no bidirectionally active distinct pair, and at least three distinct unoriented nonzero axes in every row. Let η_n=max_nonzero | ||w_i||²/δ_n−1 |→0. Branch sizes n_i positive integers, prices π_i>0, normalized prices W_i=π_i/n_i. All maximum and total masses below are over actual positive-price NONZERO labels, including arbitrary copies.

Define N_tot=Σ n_i, n_max=max n_i, P_tot=Σ π_i, π_max=max π_i and R=W_max/W_min≥1 in each row. The new conclusions are:

1. Every ray has an incident collapsing angular gap, uniformly: max over projective axes of min(left adjacent projective gap,right adjacent projective gap)→0. This holds with unbounded and variable axis counts.
2. R (N_tot/n_max)→∞ and R (P_tot/π_max)→∞. Thus no such near-equality sequence can have both bounded normalized-price spread R and bounded effective branch-support mass ratio N_tot/n_max, or both bounded R and bounded effective price-support mass ratio P_tot/π_max. These bounds do NOT require bounded absolute branch sizes, bounded absolute prices, or bounded label/axis count.
3. In particular bounded positive-price nonzero label count together with bounded normalized-price spread R excludes a near-equality sequence, even if branch-size and price dynamic ranges both become unbounded. If axis count remains bounded, the two orthogonal projective limit clusters from #1642 each contain at least two distinct actual axes. All these are necessary escape conditions, not a full unequal-radius or t→1 obstruction.

## 2. No isolated axis with two macroscopic incident gaps

The prior #1642 theorem implies t_n→1 and uniform gap degeneration: every consecutive projective (equivalently oriented, modulo antipodal duplication) angular gap is uniformly close to either zero or π/2. Suppose the first new assertion fails. Then for some fixed ε>0 there is an infinite subsequence and an actual projective ray in each row whose TWO incident projective gaps are each at least ε. Along that subsequence both gaps must tend to π/2 by the uniform gap degeneration. Rotate the selected ray to projective angle 0. Write the following projective gap as g_+ and the preceding gap as g_−, both in (0,π/2) by #1637. Projective circle length is π, so EVERY other projective axis representative lies in the single interval
  [g_+, π−g_−].
Since both endpoints tend to π/2, this interval has width →0 and its position tends to the orthogonal direction. Crucially this geometric enclosure is the same for every other actual axis, even if their number grows without bound. There is exactly one actual projective axis outside this interval: the selected isolated axis at zero. Same-sign multiplicities do not create new axes.

There are at least two other actual distinct axes, because m≥3. Pick any two consecutive projective axes from that complementary interval, lift their representatives to the oriented circle in the same interval, and choose any actual labels from their signed classes. They form an adjacent acute pair with angle γ_n→0: their gap is at most the interval width and is strictly positive before the limit. They are forced by their positive dot to an actual four-distinct-ray atom, by #1637, with two intermediate angles measured relative to the first endpoint a as
 θ_x=π−s, θ_y=π+γ_n+r,   0<s,r<π/2.
Here the first endpoint can be chosen either by angular orientation or by normalized price orientation with reflection; the same geometric conclusion holds. The uniform collapsing-edge lemma from the physical moment theorem applies to ANY collapsing adjacent edge, not only a smallest one: t_n→1, η_n→0, γ_n→0 force s,r→π/2 for every selected true atom. This lemma was proved by selecting a possibly offending atom and taking its two-angle subsequence, then using the normalized additive gain identities at coincident endpoints. No bounded label count, no price convergence, no uniform prior separation is assumed.

The selected endpoints tend to the orthogonal projective direction π/2 relative to the isolated selected ray. The two intermediate rays, by s,r→π/2, both have limiting PROJECTIVE direction zero (opposite oriented directions are identified projectively). But every actual projective axis other than the isolated selected axis lies in [g_+,π−g_−], tending uniformly to π/2. Thus each intermediate's projective axis must be the isolated selected axis for all sufficiently late rows. This is impossible: the adjacent endpoint theorem requires the actual four-ray atom to have FOUR DISTINCT AXES (a strict nonorthogonal selected pair excludes every paired axis by #1599). In particular x,y cannot be two opposite or duplicate rays of one actual axis. Contradiction.

It follows that every projective ray uniformly has at least one incident gap tending to zero: otherwise the offending choice above would exist. Equivalently max_i min(g_{i−1},g_i)→0. Each signed ray of that axis inherits the same two incident gaps by antipodal invariance; if a projective gap crosses the modulo-π cut, choose the corresponding oriented lift. Thus one of its two oriented neighboring classes is a collapsing adjacent ray, regardless of copies.

When the axis count is bounded, take a fixed-m subsequence and rotate, label the projective directions increasingly, and extract angle limits as in #1642. Exactly two projective gap limits are π/2, all others zero. If a resulting cluster were singleton, that actual axis would have both incident gap limits π/2, contrary to the new uniform assertion. Hence each limiting cluster contains at least two distinct actual projective axes. This fixed-m conclusion is a corollary; the uniform assertion itself requires no fixed-m extraction.

## 3. Global effective-support lower bounds from actual physical moment escape

In each row choose any actual label j with largest branch size n_j=n_max (ties arbitrary), using only nonzero positive-price labels. By Section 2, choose its incident neighboring signed ray of smaller angle and any actual label from that class. This forms a collapsing adjacent pair in the sequence, even if the maximizing label's class changes between rows or has copies. The positive dot of the distinct adjacent rays gives strict C>1>t, so their actual normalized prices are distinct by #1610. Let a be the higher W label and b the lower. Thus the chosen max-branch label j is either a or b.

The previous physical moment theorem provides, for either of its two disjoint intermediate label unions J, the exact bounds
  n_a/Σ_{i∈J} n_i≤κ_n,  π_b/Σ_{i∈J} π_i≤κ_n,
where κ_n>0 tends to zero along ANY such chosen collapsing edge sequence. The uniform coefficient conclusion follows from the same projected actual balances and normalized additive angle limit, and its proof allowed arbitrary variable labels and axes. No choice of price extrema was assumed in that result.

If j=a, then n_a=n_max and Σ_J n_i≤N_tot, so
  κ_n ≥ n_a/Σ_J n_i ≥ n_max/N_tot.
Since R≥1, R N_tot/n_max≥1/κ_n.
If j=b, then π_b=n_max W_b≥n_max W_min, whereas
 Σ_J π_i = Σ_J n_i W_i ≤ W_max N_tot.
The second sector ratio yields
  κ_n ≥ π_b/Σ_J π_i ≥ n_max W_min/(N_tot W_max).
Again R N_tot/n_max≥1/κ_n. No assumption on which side of the chosen pair the max branch label falls, no comparison of raw π ordering with W ordering, and no issue with ties in choosing the max branch label. This proves R(N_tot/n_max)→∞.

For the other assertion choose any actual label j with largest raw price π_j=π_max, select its collapsing incident neighbor and any label on that class, order the endpoints by their actual distinct normalized prices, and apply the same moment theorem with its own κ'_n→0.
If j=b, directly κ'_n≥π_max/P_tot, so R P_tot/π_max≥1/κ'_n.
If j=a, then n_a=π_max/W_a≥π_max/W_max, whereas
 Σ_J n_i = Σ_J π_i/W_i ≤ P_tot/W_min.
The first sector ratio yields κ'_n≥π_max W_min/(P_tot W_max), hence R P_tot/π_max≥1/κ'_n. This proves the other divergence.

Both effective mass ratios are at least one and at most the actual number of positive-price nonzero labels, but may remain bounded even if that label number grows (a small number of labels can dominate the total). Thus the effective-mass statement is strictly stronger than a bounded-count statement. If R stays bounded, BOTH effective support mass ratios must diverge, hence so must the actual label count. Conversely if label count stays bounded, R itself must diverge; unbounded n or π ratios by themselves are insufficient to escape. More formally, for each finite bound B on either product R N_tot/n_max or R P_tot/π_max, there is a positive nonconstructive heterogeneity threshold ε(B)>0 uniform all t,m,angles and same-sign copies: a sequence violating every positive threshold contradicts the corresponding divergence. We have not proved an explicit optimal ε(B), nor ruled out simultaneous divergence of the stated physical scales.

## Exact replay

Independent exact integer angular enclosure replay checks projective circles with both incident gaps near π/2: all other axes in the forced complementary short arc, a neighboring edge there has angle tending zero, and any two intermediate projective directions within their allowed near-orthogonal offset bands can only coincide with the isolated axis, never give two distinct axes. Rational exact mass replay checks both max-label choices, both actual normalized-price orientations, and subset sector sums against the effective branch/price total lower bounds. These are independent algebraic/combinatorial controls, not physical realizations. The universal sequence proof is analytic and uses actual moment inequalities, not finite-grid enumeration.
