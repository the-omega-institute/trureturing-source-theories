# RT uniform all-price threshold mass concentration and positive-zero moment localization

Dec 30 2026. Actual finite row moment conversion #1524/#1599, normalized price order #1610, collapsing-sector actual moment theorem #1643, global effective-support escape #1648, and the new global two-cluster/four-extreme mass concentration theorem #1652 are assumed as suppliers. This result strengthens branch and raw-price totals at the two extremes to simultaneous mass concentration across ALL normalized price thresholds, with no bound on normalized-price spread, label count, or absolute branch masses. The key new physical inequality must group partial moments by actual intermediate label BEFORE taking a minimum.

## 1. Hypotheses and definitions

Consider any hypothetical sequence of genuine finite reciprocal rank-two no-both-active optimal recovery rows on positive-price supports, with 0<t<1, δ=1−t, C_ij=√(M_ij M_ji)≥t, G=C−J PSD rank two, every nonzero feature reciprocal antipodal, at least three distinct unoriented nonzero axes, and η=max_nonzero| ||w_i||²/δ−1 |→0. Branch n_i positive integers, price π_i>0, W_i=π_i/n_i; reference k>0. The immediately preceding global two-cluster theorem implies t→1 and all signed actual nonzero labels partition four shrinking oriented clusters S and their respective two orthogonal clusters T,T′ (with arbitrary actual label counts and copies). It also supplies uniform projected true-atom inequalities for EVERY pair of actual labels within a cluster.

For every real threshold s>0 define
 m_i(s)=n_i min(W_i,s)=min(π_i,s n_i),
 M_S(s)=Σ_{i∈S}m_i(s),
 M_tot(s)=Σ_i m_i(s).
These are actual normalized-price threshold masses, not new labels or assumed statistical weights. The theorem proves the following uniform statement: there is a common κ_n→0 such that for every row sufficiently late, for EVERY s>0, for each cluster S and either orthogonal target T,
 M_S(s)−m_{j_S(s)}(s)≤κ_n M_T(s).
Here j_S(s) can be chosen among at most two immediately bracketing normalized-price labels of S, specifically the highest-W label ≤s and the lowest-W label >s (choose the larger threshold mass if both exist). Consequently
 (1−κ_n)M_tot(s)≤Σ_S m_{j_S(s)}(s)≤4 max_i m_i(s)
simultaneously for all s>0. It recovers the branch and price total concentration as s→0 and s→∞, but is strictly stronger and makes no price-range assumption.

## 2. Refined actual partial moment inequality for a same-cluster pair

Choose any pair of actual selected labels in one oriented cluster, order higher normalized price as a and lower as b, W_a>W_b strictly. Positive dot gives C_ab>1>t, so L_ab>0 and genuine true atom. Every true atom containing both endpoints has exactly two other nonzero intermediate labels, one in each orthogonal cluster, with their W strictly between W_a,W_b. For same-sign copies their intermediate gauges may coincide at floor, but both endpoint-intermediate pairs are strict; no middle active saturation is used. Let J=J_T(a,b) be the union of actual intermediate labels in the chosen orthogonal target T among those atoms.

The preceding geometric proof yields in EACH selected atom z_a+z_b≤r z_i (i its unique intermediate label in target T), with common r≥0 tending to zero uniformly across all chosen same-cluster pairs, labels, copies, atoms and target sectors. In the actual row L_ij=Σ_all atoms z_i z_j, nonnegative. For each i∈J, let Ω_i be the subset of atoms containing a,b whose unique target intermediate is i. These sets partition the atoms containing a,b; the product z_a z_b vanishes on others. Define partial moments
 L_ab^(i)=Σ_{ω∈Ω_i}z_a z_b,
 L_ib^(i)=Σ_{ω∈Ω_i}z_i z_b,
 L_ai^(i)=Σ_{ω∈Ω_i}z_a z_i.
Multiplying the same per-atom inequality by z_b, then by z_a, and summing within THIS group gives
 L_ab^(i)≤r L_ib^(i),   L_ab^(i)≤r L_ai^(i).
Therefore
 L_ab^(i)≤r min(L_ib^(i),L_ai^(i))≤ r min(L_ib,L_ai).
The last step uses nonnegative atoms and monotonicity of minimum in both arguments; extending the partial sums to the full law is legitimate. Summing over the disjoint actual-label groups gives the new stronger estimate
  L_ab ≤ r Σ_{i∈J} min(L_ib,L_ai).             (1)
It is NOT obtained by taking the minimum of two prior global sums (which would in general be insufficient).

All pairs a,b and a,i and i,b are strict C>t with W_a>W_i>W_b. Actual literal route saturation is
 L_ab=(C_ab/t)k n_a π_b,
 L_ib=(C_ib/t)k n_i π_b,
 L_ai=(C_ai/t)k n_a π_i,
using the exact moment conversion of #1524/#1599, not its reciprocal. Substituting into (1), cancelling k/t>0, and using C_ij≤C_max=1+δ(1+η), C_ab>1, yields
 n_a π_b C_ab≤r Σ_i min(n_i π_b C_ib,n_a π_i C_ai)
                 ≤r C_max n_a Σ_i min(n_i (π_b/n_a),π_i).
Divide by positive n_a C_ab. Put s_0=π_b/n_a>0 (this need not lie between the endpoint normalized prices) and κ=r C_max, common rowwide bound tending to zero. Then
  π_b≤κ Σ_{i∈J}m_i(s_0).                    (2)

For every s≤s_0, min(s n_i,π_i) ≥(s/s_0) min(s_0 n_i,π_i): the right side is at most both s n_i and π_i. For s≥s_0 the threshold mass is monotone. Since min(s n_a,π_b)=(s/s_0)π_b for s≤s_0 and equals π_b for s≥s_0, (2) therefore proves
  min(s n_a,π_b)≤κ Σ_{i∈J}m_i(s), all s>0.   (3)
Finally m_a(s)≤s n_a and m_b(s)≤π_b, so
  min(m_a(s),m_b(s))≤κ Σ_{i∈J}m_i(s).       (4)
All constants are independent of s, and the result is separate for each disjoint orthogonal target T. Equations (1)–(4) retain the actual selected label groups and do not require an inactive or floor moment to saturate.

## 3. Exact threshold telescoping over strict normalized-price intervals

Fix one oriented cluster S and either orthogonal target T. Sort ALL its actual labels b_1,...,b_m by increasing W. Every pair in S has positive dot for late rows; the literal strict active route yields distinct W, including copies. Thus every consecutive open price interval (W_{b_j},W_{b_{j+1}}) is disjoint from all the other such intervals. For each pair choose a=b_{j+1}, b=b_j. Its J_T(a,b) consists only of labels with W strictly in that interval; these intermediate-label unions are therefore pairwise disjoint across j, even if their true atoms or multiplicities overlap elsewhere. Each selected interval is counted once in what follows.

Split at an arbitrary real s>0. Let l be the number of labels with W≤s. For pairs with both endpoints below or at s (j=1,...,l−1), m_b(s)=π_b and every intermediate W_i<s or ≤s also has m_i(s)=π_i. Use the preceding exact raw-price linear sector inequality π_b≤κΣ_{i∈J}π_i, obtaining m_{b_j}(s)≤κΣ_{i∈J}m_i(s). For pairs with both endpoints above s (j=l+1,...,m−1), m_a(s)=s n_a and all intermediates also have W_i>s. Multiply the actual branch-size linear inequality n_a≤κΣ n_i by s>0, obtaining m_{b_{j+1}}(s)≤κΣ_{i∈J}m_i(s). These linear inequalities use exactly the same rowwise uniform bound κ=r C_max (from the physical moment theorem and C_ab>1).

If 0<l<m there is precisely one bracketing consecutive pair, b_l lower and b_{l+1} higher. Use (4) for that pair. Its strict intermediate-label interval is disjoint from all the other consecutive intervals even when W_{b_l}=s (lower convention includes equality). Summing all the bounds has left side
 Σ_{j=1}^{l-1}m_{b_j}(s)+Σ_{j=l+2}^m m_{b_j}(s)+min(m_{b_l}(s),m_{b_{l+1}}(s))
   = M_S(s)−max(m_{b_l}(s),m_{b_{l+1}}(s)).
The right side is at most κ M_T(s) by disjoint label intervals and nonnegative threshold masses. This proves the stated cluster bound. If l=0 (all above), remove the first label and sum only the branch inequalities. If l=m (all below), remove the last label and sum only the raw-price inequalities. Empty sums or singleton clusters cause no problem. Any exact tie of m values between the two bracketing labels permits either as representative; W itself is strict within S.

Finally choose T to be the +π/2 oriented successor of S among the four clusters, a bijection. Summing over the four S counts each target total precisely once. Hence (1−κ)M_tot(s)≤Σ_S m_{j_S(s)}(s)≤4 max_i m_i(s). All constants hold for every s, including thresholds that change with n, so this is simultaneous uniform concentration across the whole positive price axis.

## 4. Actual positive-price zero feature: physical cross-zero localization

The preceding theorem needs no zero feature. In the specific rank-two positive-zero local CP-gap branch, fix a positive-price zero label o and assume the previously established pair-only zero-containing nonzero support condition (#1599; the full zero-simplex branch is already CP-equality). The actual normalized price W_o=π_o/n_o is positive. For every nonzero label i, C_io=1>t and W_i≠W_o by strict actual price order. If W_i>W_o, the actual active i→o route gives L_io=(k/t)n_i π_o. If W_i<W_o, active o→i gives L_io=L_oi=(k/t)n_o π_i. Thus EXACTLY
  L_io=(k n_o/t) min(n_i W_o,π_i)=(k n_o/t)m_i(W_o).
Threshold concentration here is precisely concentration of the actual cross-zero product moments, not just an auxiliary total. By #1599 actual pair-only zero contacts supply per-axis side balances Σ_{i in axis,W_i>W_o}n_i w_i=0 and Σ_{i in axis,W_i<W_o}π_i w_i=0. Multiplying the first by W_o, these imply
  Σ_{i in axis,side}m_i(W_o) w_i=0
on each axis and EACH occupied side separately. Therefore opposite signed masses on a given axis and side satisfy exact reciprocal magnitude ratio. Write p_+,p_− for the normalized feature magnitudes on that axis (p_+p_−=1), and M_+,M_− for the corresponding total threshold masses on the two signs for that side. The exact balance is p_+ M_+=p_− M_−. Uniform near-equal magnitudes imply M_−/M_+→1 uniformly for any occupied such axis-side pair (both positive).

As a concrete localization consequence, write M=M_tot(W_o) and use the selected representative j_S=j_S(W_o). All other labels in S jointly have threshold mass ≤κ M_T≤κ M. Along any subsequence where a particular oriented cluster S has M_S/M bounded below by a positive constant, its representative has m_{j_S}/M bounded below by that constant minus κ. In the opposite sign cluster of the SAME projective axis, exact per-axis-side balance forces a comparable mass on the same actual axis and same W_o side (regardless of duplicates). If its selected threshold representative did not lie on that axis and side, this positive fraction would be in its remainder, which is at most κ M, contradiction for sufficiently late rows. Thus every significant cluster's threshold representative is paired with its opposite-cluster representative on the same actual unoriented axis and the same side of W_o. Equivalently the actual total nonzero cross-zero moment asymptotically concentrates on at most two reciprocal label pairs, ignoring clusters whose mass fraction vanishes. This is a mass localization, not an assertion all other axes or cross-zero moments are exactly zero: every actual positive-price label still has strict positive zero co-contact.

The threshold theorem and this zero-contact localization do not yet give a contradiction for arbitrary diverging W spread, arbitrary branch dimensions and extreme-label masses. They expose the remaining structure and preserve the distinction between asymptotic mass domination and exact physical feasibility.

## Replay

Exact rational replay checks grouping partial nonnegative moments by actual intermediate labels before minimum, synthetic positive literal-factor cancellation at s_0, all-s scaling inequality on rationals, bracketing below/above/at/across exact strict W values, disjoint target-label sums, global four-representative threshold concentration, and exact zero-route normalization and reciprocal-side mass balance. The synthetic accounting tests are not actual full recovery row constructions. The proof supplies the universal inequalities analytically using actual literal moments and the previously reviewed global cluster geometry.
