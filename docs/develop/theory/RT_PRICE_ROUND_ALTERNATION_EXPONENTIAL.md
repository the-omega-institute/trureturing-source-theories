# RT strict price-round alternation, exponential physical escape, and cyclic first/last-order obstruction

Dec 30 2026. Uses the actual reciprocal planar row reduction #1599, literal normalized price and moment order #1610/#1524, planar arity #1632, adjacent geometry #1637, near-isotropy threshold/angle degeneration #1642, physical sector moment blow-up, global effective-support escape #1648, and the new global two-orthogonal-cluster and all-close-pair physical mass concentration theorem #1655. These prove new exact combinatorial constraints for every hypothetical near-equal reciprocal sequence and a quantitative price-round escape. They do not yet exclude block/nested price-round ordering or unrestricted diverging normalized price spread.

## 1. Hypotheses and four clusters

Consider a hypothetical sequence of genuine finite reciprocal rank-two optimal recovery rows with positive-price support, G=C−J PSD rank two, C_ij=√(M_ij M_ji)≥t, 0<t<1, no bidirectionally active distinct pair, all nonzero features having reciprocal antipodal partners, ≥3 distinct projective axes, and η=max_nonzero| ||w_i||²/(1−t)−1 |→0. All labels may repeat their signed class, and their number, branch sizes, and reference dimension may be unbounded. Set W_i=π_i/n_i>0.

By #1642/#1655, t→1 and for every sufficiently late row ALL nonzero actual labels partition four disjoint shrinking oriented clusters, in cyclic angular order A+,B+,A−,B− about orthogonal directions. Both projective clusters contain at least two distinct actual axes. Every positive-dot pair within any one oriented cluster has W strictly distinct and genuine true co-contact. Every atom containing those chosen endpoints has exactly four nonzero labels, selected pair at gauge endpoints, and one other label in EACH orthogonal oriented cluster; both intermediate W strictly between the endpoints. This applies equally to selected same-ray copies (the duplicate midpoint contact). The true endpoint/intermediate projections and exact saturated moment inequalities give a common κ_n>0→0 such that for any selected same-cluster pair high-price a, low-price b, and either target orthogonal sector T,
 n_a≤κ_n Σ_{i∈J_T(a,b)} n_i,
 π_b≤κ_n Σ_{i∈J_T(a,b)} π_i,
where J_T is the union of actual target intermediate labels in all atoms containing the selected endpoints. These are the actual linear sector inequalities of the previous moment theorem.

## 2. Exact orthogonal-cluster price alternation and unique supports

Fix two orthogonal oriented clusters S and T (one of the A signs and one of the B signs). Every limiting normalized dot across them is zero uniformly. Thus ℓ_ij=(C_ij−t)/(1−t)=1+v_i·v_j>0 for ALL cross pairs for sufficiently late rows, since the angular widths shrink and normalized magnitudes converge uniformly to one. Hence C_ij>t and actual route price order forces DISTINCT W for every S,T pair. Within either cluster every pair C>1 likewise forces distinct W, including copies.

Order the merged actual labels of S∪T by increasing W, with no ties. Between ANY two consecutive S labels (within S's own price order), there must be at least one actual T label strictly between them, because their genuine true co-contact necessarily has an intermediate in T at strict intermediate price. Between any consecutive T labels there must likewise be at least one S label. Therefore the merged two-symbol price sequence alternates EXACTLY: a repeated consecutive symbol in the merged list would violate the corresponding existence condition. In particular the actual label counts m_S,m_T differ by at most one; opposite cluster counts differ by at most two via either orthogonal cluster. This is a finite label statement regardless of number of distinct projective axes or duplicates.

For any same-cluster consecutive-price pair a,b, the unique intervening label of each orthogonal target cluster is consequently fixed by its actual normalized price. Every genuine atom containing a,b has exactly these two nonzero intermediates, no other nonzero label (paired axes cannot coexist). Thus the nonzero support is UNIQUE as an ACTUAL-label set, though the atom weights or zero labels need not be unique. The two intermediate labels must occupy DISTINCT PROJECTIVE AXES, even in a duplicate endpoint contact (the duplicate block's two remaining rays both have strictly negative dot to the repeated ray and cannot be antipodal). The middle labels may have equal W if they belong opposite signs of one projective cluster; this does not affect the strict W interval of each nor the pairwise orthogonal S,T alternation, since those comparisons never involve a tie. No artificial total extension is needed for each orthogonal pair.

## 3. Exact exponential escape along interior price rounds

For the fixed orthogonal pair S,T, let S_1,...,S_m be the actual labels in increasing W within S, m=m_S. For each k=1,...,m−1, exact alternation supplies a unique T label T_j with
 W_{S_k}<W_{T_j}<W_{S_{k+1}}.
In the same-cluster consecutive pair (high a=S_{k+1}, low b=S_k), the entire target union J_T equals the singleton {T_j}, so prior physical moment bounds become
 n_{S_{k+1}}≤κ n_{T_j},     π_{S_k}≤κ π_{T_j}.        (1)
For every interior k=2,...,m−2, there is also a T label immediately preceding S_k in the merged order and a T label immediately following S_{k+1}: the gaps of preceding and following consecutive S pairs exist by k bounds and alternation. These are T_{j−1} and T_{j+1} in T's own order. Hence T_{j−1},T_j are consecutive T labels, with unique S_k between their prices, and T_j,T_{j+1} are consecutive T labels with unique S_{k+1} between. Applying the literal single-target moment bound to those pairs yields
 n_{T_j}≤κ n_{S_k},          π_{T_j}≤κ π_{S_{k+1}}.     (2)
Combining (1),(2) gives the exact inequalities for every interior k:
 n_{S_{k+1}}≤κ² n_{S_k},
 π_{S_{k+1}}≥κ^(−2) π_{S_k},
 W_{S_{k+1}}/W_{S_k} ≥ κ^(−4).
For sufficiently late rows 0<κ<1. If m≥4, the interior k=2,...,m−2 contains exactly m−3 steps (for m=4 precisely the one step S_2 to S_3). Telescoping them gives
 n_{S_2}/n_{S_{m−1}} ≥ κ^(−2(m−3)),
 π_{S_{m−1}}/π_{S_2} ≥ κ^(−2(m−3)),
 W_{S_{m−1}}/W_{S_2} ≥ κ^(−4(m−3)).
Thus global branch-size dynamic range, raw-price dynamic range and normalized-price spread are at least these respective lower bounds. No extrapolation includes the possibly missing first/last T neighbors. For m≤3 this particular telescoping bound is vacuous; earlier normalized-price spread divergence remains valid. These estimates are independent of the size of the other two clusters, and apply to actual label counts including copies (not just projective ray counts). Price, branch and normalized-price ranges must grow at least exponentially in the interior rounds if the count grows, with κ→0. They impose no upper constraint on these quantities; actual feasibility with such escaping scales is not asserted.

## 4. Uniform angular orientation of price rounds in all close clusters

We need an exact sign fact for distinct same-cluster rays (not assumed angular neighbors). Select actual higher-price endpoint a and lower b of a positive same-cluster pair. For all sufficiently late rows its true residual atom is ordered a,x,y,b with four distinct signed rays, unless endpoints are copies. In the distinct-ray case all four gauge levels are strict, and x,y are respectively the higher- and lower-price intermediates. Their directions converge uniformly to opposite perpendicular rays of the common endpoint cluster by #1655. Assume the distinct a→b signed angular displacement is positive, rotate a to angle 0 and b to angle γ∈(0,π/2) tending uniformly to zero. If displacement is negative reflect the coordinates; this exchanges perpendicular signs.

The exact reciprocal radial bounds give
 w_a·w_b≤||w_a||² and w_a·w_b≤||w_b||²:
 indeed apply floor G_{a'b}≥−δ to actual partner w_a'=−δ w_a/||w_a||², divide the negative scalar, and similarly reverse. Let A=w_a−w_b≠0. Then A·w_a≥0 and A·w_b≤0. Since a direction is 0 and b direction is γ, A has direction in the CLOSED wedge [−π/2,γ−π/2]: the first dot confines its representative angle to [−π/2,π/2], and the second requires cos(angle−γ)≤0, which within that interval means angle≤γ−π/2. This proof uses exact radial support, so holds even if γ is arbitrarily tiny compared to magnitude variation and even when a radial inequality is an equality. In particular the direction of A converges uniformly to −π/2 as γ→0, irrespective of its nonzero size.

Suppose x is in the negative-perpendicular target and y in the positive-perpendicular target. Then B=w_y−w_x is a sum of two positive-magnitude vectors whose directions both converge uniformly to +π/2 (y and −x). Its direction lies in that narrow cone, independent of their magnitude ratio. Consequently A·B<0 for sufficiently late rows uniformly: for example if γ<π/8 and both those directions differ by <π/8 from +π/2, the angular difference is strictly between π/2 and 3π/2. But the actual ordered gain quotients give C_ay>C_ax and C_bx>C_by (strict four distinct gauge levels). Thus
 (w_a−w_b)·(w_y−w_x)=(C_ay−C_ax)+(C_bx−C_by)>0,
contradiction. Therefore, if the higher-price to lower-price endpoint angular displacement is positive, x (higher-price intermediate) is in the positive-perpendicular target and y (lower-price intermediate) in the negative-perpendicular target; if the displacement is negative the signs reverse.

For increasing normalized price through a cluster (low endpoint b followed by high endpoint a), an intermediate price order with positive-perpendicular target first (lower W) and negative-perpendicular target second forces the angular step b→a to be nonnegative, and the reverse target order forces nonpositive. For distinct rays this is strict, by the preceding fact and its reflected version. If endpoints are same-ray copies, their angular step is zero automatically and either middle W order or a tie is harmless. For DECREASING normalized-price lists, the same monotonic rule applies: the first endpoint is high a and second low b; if intermediate first (higher W) is positive-perpendicular and second negative-perpendicular then a→b is nonnegative, and reverse implies nonpositive. Angular offsets in each shrinking oriented cluster may be measured in one continuous local interval, so there is no angular wrap within a cluster. The positive-perpendicular target is the next cluster in cyclic oriented order, uniformly for any endpoint in that cluster.

## 5. Cyclic interleaved first-occurrence order across the four clusters is impossible

Consider the entire increasing-W label sequence of the four clusters, permitting an arbitrary fixed total tie extension for opposite clusters (orthogonal clusters cannot tie each other). Suppose its first occurrences are cyclically interleaved in angular order, say A+,B+,A−,B− (a cyclic rotation is equivalent), or anti-cyclic A+,B−,A−,B+. Because every consecutive comparison in such an interleaving is between orthogonal clusters, these first-occurrence comparisons are strict regardless of any tie extension.

First take cyclic case S_0=A+, S_1=B+, S_2=A−, S_3=B−. Then positive-perpendicular target of S_i is S_{i+1} (indices modulo 4). From exact two-cluster alternation, if an orthogonal cluster S starts before T, their kth labels satisfy S_k<T_k<S_{k+1} whenever defined, and m_S∈{m_T,m_T+1}. (Here inequalities refer to increasing actual W.) Apply this to all four orthogonal cluster pairs using the assumed first-occurrence order:
 S0_k<S1_k<S0_{k+1},
 S1_k<S2_k<S1_{k+1},
 S2_k<S3_k<S2_{k+1},
 S0_k<S3_k<S0_{k+1}.
These relations concern the indexed labels actually present, not a claim that every cluster count is equal.

We check the relative order of the two unique intermediates of EVERY consecutive pair in each cluster, including unequal count boundaries:
* For S0_k,S0_{k+1}, targets S1_k and S3_k. Since S2 starts before S3, m_S2≥m_S3≥k, so S2_k exists and S1_k<S2_k<S3_k. Thus the positive-perpendicular target comes first.
* For S1_k,S1_{k+1}, targets S2_k and S0_{k+1}. Since S0 starts before S3, m_S3≥m_S0−1≥k, so S3_k exists and S2_k<S3_k<S0_{k+1}. Positive-perpendicular first.
* For S2_k,S2_{k+1}, targets S3_k and S1_{k+1}. Since S0 starts before S1, m_S0≥m_S1≥k+1, so S0_{k+1} exists and S3_k<S0_{k+1}<S1_{k+1}. Positive-perpendicular first.
* For S3_k,S3_{k+1}, targets S0_{k+1} and S2_{k+1}. Since S1 starts before S2, m_S1≥m_S2≥k+1, so S1_{k+1} exists and S0_{k+1}<S1_{k+1}<S2_{k+1}. Positive-perpendicular first.

Every comparison is strict (the chains run through orthogonal pairs), even though arbitrary intermediate signs of the same projective cluster could in general have W ties. By Section 4 the actual angular sequence of labels in each of the four increasing-W lists is nondecreasing in its local oriented cluster. This includes any repeated labels at the same angular ray with zero step; multiplicities need not agree across opposite signs.

The two oriented clusters S1 and S3 consist of the opposite signs of precisely the same set of distinct B projective axes. Each axis has at least one label on each sign by reciprocal partners. Thus the sets of DISTINCT local projective angle offsets of S1 and S3 are identical, even if their copy multiplicities and price lists differ. Both nondecreasing lists start at their minimum angle. Their first actual labels S1_1 and S3_1 therefore belong to the same projective B axis and are reciprocal antipodal ray classes. But S0 contains at least two actual distinct axes (global two-cluster/no-isolated result), hence it has a first consecutive price pair S0_1,S0_2. Its unique two intermediate labels are exactly S1_1 and S3_1 by alternation. This would put a paired antipodal axis in that true atom, prohibited by the actual four-ray/duplicate endpoint support theorem. Contradiction.

For anti-cyclic first order S0=A+,S1=B−,S2=A−,S3=B+, the SAME strict indexed chains hold, but S_{i+1} is now the negative-perpendicular target. Thus all four angular sequences are nonincreasing, their first B signs correspond to the same MAXIMUM projective offset axis, and the identical first S0 pair contradiction follows. Cyclic rotations of either enumeration make no difference. This excludes every interleaved-family first-occurrence pattern (A-family, B-family, A-family, B-family or vice versa) in the four-cluster normalized-price order, whether cyclic or anti-cyclic.

The same proof applies to the DECREASING W list: cross-cluster alternation remains exact, unique intermediates still lie between endpoints, and Section 4 explicitly covers descending order. The first occurrences in that list are the reversed last occurrences in increasing W. Therefore cyclic or anti-cyclic interleaving of the LAST occurrences is also impossible. Opposite-sign tie extensions do not create exceptions because all chains forcing the interleaving are strict cross-family comparisons.

The remaining block/nested first/last order patterns (adjacent opposite-family grouping instead of four-symbol interleaving) are NOT excluded by this theorem. It also does not rule out the exponential branch/price escape established above. No claim of arbitrary unequal-radius or unrestricted RT solution is made.

## Replay

Independent exact finite-word replay enumerates bounded four-symbol orders satisfying all orthogonal pair alternations, checks unique intervening target labels and count differences, and independently checks the strict indexed target-order chains under cyclic and anti-cyclic first occurrence and reversed last occurrence, including unequal counts. Integer-angle cone replay checks the exact radial wedge versus opposite intermediate orientation sign. Rational integer-power synthetic price/branch accounting verifies all interior telescoping exponents including m=4. These word/geometric/arithmetic tests are controls only, not actual full physical recovery law realizations; the universal theorem follows from exact price order, reciprocal radial support and literal saturated moment inequalities.
