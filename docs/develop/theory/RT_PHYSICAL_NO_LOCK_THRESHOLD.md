# Actual source-cap obstruction to small loss in no-lock PSD rows

Dec 30 2026. Prospective dec30-rt-physical-no-lock-threshold-prereg.md. This completes t→0 exclusion using the actual physical budget, stronger than the initially proposed abstract t→0 atom classification. Library-first read protected source-theories dev RT_NONUNIFORM_SIGNED_RANK_ONE_FOUR_CP.md #1524 blob ea147f394a2beda4519b33113abfb9e77e85faca §2 (actual cost/cap convention independent of subsequent rank-one restriction), #1599 blob52f1a656a6c98cf40217a5a2231b0bd616fffcab (PSD feature notation and route conversion); protected trureturing IncidenceRecoveryCone.lean f3fdd5832553773cfcb2c706204994a12571ebd5. The result uses physical cap ≤1 per source, not just a generic PSD geometric gate with arbitrary caps. No compiler or native claim.

## Universal threshold

Let an actual finite feasible recovery row on positive-price support have M=tJ+B≥t, 0<t<1, B entrywise nonnegative, C_ii=M_ii,C_ij=√(M_ij M_ji), G=C−J PSD, no bidirectionally active distinct pair. Let n_i,k positive integers, q_i=min(n_i,k), literal costs c_ii=n_i q_i,c_ij=k n_i for i≠j, source j budget Σ_i c_ij B_ij≤γ_j≤1. Here a_{ij}=c_{ij} B_{ij} are physical route masses; all costs≥1. No optimization or exact dual law needed beyond the stated matrix class. Real PSD features w_i, g_i=||w_i||²≥0. Then:

1. If there are at least two labels, t≥1/2. At t=1/2 the row has at most two labels; with two labels necessarily B=I, G diagonal 1/2 and cross −1/2 (rank one).
2. If rank G≤2 and there are ≥4 labels, t≥1/√2. If rank G=2 and an actual positive-price zero feature exists with another label, same threshold. For ≥5 labels a strictly positive-dot pair is forced in the all-nonzero planar case, so t>1/√2.
3. In the near-unit rank-two no-zero class η=max_i|g_i/δ−1|<1, δ=1−t, with ≥m≥4 actual labels (copies counted), set c_m=cos(2π/m)≥0. Then
 [1+(1−t)(1−η)c_m]² ≤ t[3t−1+(1−t)η].
In particular liminf t for η→0 and ≥4 labels is ≥(1+√13)/6, and for unbounded counts is ≥(√41−3)/4. No need exact reciprocity, no t→0 escape in actual capped model. The full four-cluster t→1 regime remains open.

## Proof from own and active source cap

For any j, own B_jj=C_jj−t=1+g_j−t=δ+g_j. Its physical cost c_jj B_jj≤1, so 0≤g_j≤t, and also n_j q_j(δ+g_j)≤1. For any distinct pair i,j, if both routes floor then C_ij=t and G_ij=−δ. PSD Cauchy gives δ≤√(g_i g_j)≤t, hence t≥1/2.

Otherwise exactly one route is active. Relabel it i→j, so M_ij=C_ij²/t, M_ji=t, B_ij>0. Actual source-j cost gives
 k n_i B_ij + n_j q_j B_jj≤1.
Since each weight≥1, B_ij+B_jj≤1. Thus M_ij=t+B_ij≤2t−g_j, and C_ij²≤t(2t−g_j). Meanwhile C_ij=1+w_i·w_j≥1−√(g_i g_j)≥1−√(t g_j)>0 (t<1). Put x=√(g_j/t)∈[0,1]. Then
 (1−tx)²≤t²(2−x²), hence 1/t≤x+√(2−x²)≤2.
The last bound is Cauchy on (x,√(2−x²)) against (1,1), or (x−1)²≥0 after squaring 2−x≥0. This proves t≥1/2 for both possible routes. If equality t=1/2 in the strict case, both inequalities force x=1 and g_j=t; then B_jj=1, so B_ij=0 by cap, contradiction. Thus at t=1/2 every distinct pair is both-floor. Its G_ij=−1/2 and PSD Cauchy with g_i≤1/2 forces g_i=1/2 for all labels having a distinct partner. Three such labels contradict PSD by all-ones vector: 3/2+2·3(−1/2)=−3/2. With exactly two labels B_ii=1 and B_cross=0, yielding stated rank-one G and c_ii=1 (integer branches imply n_i=1, but k arbitrary).

## Planar and near-unit strengthening

Whenever two distinct labels have w_i·w_j≥0, C≥1>t makes the pair strictly active. Previous cap gives 1≤C²≤t(2t−g_recipient)≤2t², so t≥1/√2. If dot>0 the first inequality is strict. A zero feature paired with any other also has C=1. For ≥4 nonzero planar labels choose their directions around the full signed circle (repeats allowed, gap zero). Some consecutive gap≤2π/m≤π/2 by total angle 2π; dot≥0 (strict when m≥5). Rank≤2 can be embedded in a plane; all-zero or zero cases already handled. This proves 2 (for m≥5 with zero features we do not assert strictness unless a positive dot pair exists).

For the near-unit bound, all magnitudes ≥√(δ(1−η)); the selected consecutive pair has dot≥δ(1−η)c_m, so C≥1+δ(1−η)c_m. Recipient g_j≥δ(1−η), hence t(2t−g_j)≤t[3t−1+δη]. Combine. In an η→0 subsequence with ≥4 labels, c_m≥0; 1≤t(3t−1) in limit ⇒ t≥(1+√13)/6 (positive quadratic root). If counts→∞, c_m→1 and (2−t)²≤t(3t−1) ⇒ 2t²+3t−4≥0 ⇒ t≥(√41−3)/4. These are necessary lower bounds; no attainment claim except stated elementary two-label equality, physically possible n_i=1, B=I and t=1/2 with symmetric rank-one slack. This also shows author's earlier t→0 directional conjecture is vacuously satisfied in this genuine physical class: no such actual sequence exists. Abstract uncapped row cones outside source cap are not addressed.

Exact companion replay checks actual integer cost/cap implications, both-floor and strictly active algebra, and equality endpoints on rational panels. Pure written theorem, exact controls are not inferred as universal from finite grid.
