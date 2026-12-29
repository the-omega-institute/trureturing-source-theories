# Full-cross physical moment concentration and source-cap escape without exact reciprocity

Dec 30 2026. Prereg dec30-rt-nozero-fullcross-budget-rounds-prereg.md. Actual #1524 corrected physical cost and moment identity (protected blob ea147f394a2beda4519b33113abfb9e77e85faca §2), #1562 actual rank-two raw contact arity, #1610 strict normalized-price order, and dec30-rt-nozero-unit-limit-cluster-proof.md plus dec30-rt-nozero-antipodal-three-cluster-extension-proof.md prove the new no-reciprocity limit/contact classification. Earlier reciprocal-cluster moment and alternation results #1655 and subsequent threshold theorem are credited; this extends the physical concentration/round structure to the previously uncovered NO-zero/no-exact-reciprocity branch. The new budget-rate bound uses actual c_ij=k n_i and caps ≤1, not just abstract atom constraints.

## Statement

Take any sequence of genuine finite rank2 PSD geometric slack no-bidirectionally-active positive-price optimal rows with NO zero features, t→1, δ=1−t, η=max | ||w_i||²/δ−1 |→0. Suppose directional Hausdorff limit is full orthogonal signed cross (necessary on every subsequence of hypothetical ordinary CP-gap rows by previous theorem). No exact antipodal partner or price/branch/count bounds. Partition actual labels into four shrinking oriented clusters, all nonempty. For sufficiently late rows there are common coefficients κ>0→0 and λ>0→1 with these conclusions:

(i) Orthogonal cluster merged increasing-W lists alternate exactly, counts differ ≤1, and any consecutive same-cluster pair has exactly one fixed actual intermediate label from each orthogonal cluster in every true contact. For arbitrary same-cluster pair high a, low b, actual moment bounds hold separately in each target T:
n_a≤κ Σ_J n_i, π_b≤κ Σ_J π_i, min(m_a(s),m_b(s))≤κ Σ_J m_i(s), all s>0,
where W=π/n, m_i(s)=min(π_i,s n_i), J=actual intermediate target-label union. Thus all-price four-representative concentration
(1−κ) Σ_i m_i(s)≤4 max_i m_i(s)
holds simultaneously all thresholds. Each cluster representative lies among its bracketing labels. No exact side-axis balance or radial wedge is used.

(ii) Let m be the largest actual label count of one oriented cluster, including copies. If m≥2, the genuine physical source caps force the explicit necessary rate
  2 λ k δ ≤ κ^(2m−3).
For m≥3 we also have n_{S_2}/n_{S_m}≥κ^(−2(m−2)) in that cluster's increasing-W order. In particular every all-CP-gap sequence has m≥2 and must obey δ k→0. For unbounded m the distance 1−t must shrink relative to κ at least exponentially in label count, even when k varies. No assertion that this necessary rate is sufficient or impossible.

## Actual contact geometry without antipodality

By the previous general coalescing-pair lemma, any pair in the same oriented cluster has positive dot and hence actual strict contact; uniformly every selected true atom has size four, selected labels at its two gauge endpoints, remaining labels tending to perpendicular opposite directions. The proof was based only on #1562, consecutive cut and four-unit additive classification: size3 coalescing endpoints imply third tends opposite and additive 2=0; size4 limit is uniquely (1,0,1), endpoints the only coincident pair. Thus for sufficiently late rows every atom contacting a same-cluster pair has exactly one label in each orthogonal target T,T′, including actual copies and arbitrary counts. Normalized ℓ=1+v_i·v_j for endpoint-intermediate pairs tends uniformly to 1, so those pairs actual strict C>t and the intermediate W lies strictly between endpoints. All orthogonal cross-cluster pairs, whether in a selected atom or not, also have ℓ→1 uniformly, hence strict C>t. This gives distinct W within a cluster and between orthogonal clusters. It gives no exact reciprocity of opposite signs.

Every consecutive pair of labels in one cluster requires an intermediate from either chosen orthogonal target strictly between its W. Conversely the same requirement for a consecutive pair of target labels yields exact alternating merged lists, as in the prior proof. This is independent of angular or reciprocal support orientation. Thus count difference≤1 and unique actual intermediate label in each target for consecutive endpoints, although weights or other atom details can vary. Let λ=min ℓ_ij over all orthogonal-cluster actual pairs; finite nonempty and λ→1.

## Uniform physical projection and grouped minimum

In coordinates with high endpoint a horizontal positive, choose perpendicular positive direction toward one of the target clusters. Write for selected atoms the intermediate perpendicular components α>0,−β<0 and other endpoint perpendicular component h_b (signed). Uniform limiting geometry gives horizontal components of endpoints ≥c→1 and absolute intermediate horizontal components ≤h→0, α,β→1 uniformly, h_b→0 uniformly. Let e=h/c. Exact actual balance implies
 z_a+z_b≤e(z_x+z_y),
 β z_y=α z_x+h_b z_b.
Hence
 (β−|h_b|e)z_y≤(α+|h_b|e)z_x,
 (α−|h_b|e)z_x≤(β+|h_b|e)z_y.
Denominators eventually positive and all ratios tend uniformly to one. Thus a common r=e Λ→0, Λ→2, gives z_a+z_b≤r z_i for either unique intermediate. For any nonempty selected family e>0 by positive balance; in the entirely singleton case no estimates are needed and any positive κ→0 may be chosen.

Group selected atoms by their unique actual i in target T, with partial moments L_ab^(i), L_ib^(i), L_ai^(i). Multiplication by z_b and z_a, separately in each group, gives L_ab^(i)≤r min(L_ib^(i),L_ai^(i)). Extending nonnegative partial moments and summing yields L_ab≤r Σ_i min(L_ib,L_ai), also each separate linear bound. All three pairs strictly active, ordered W_a>W_i>W_b. Literal physical L_ab=(C_ab/t)k n_a π_b, L_ib=(C_ib/t) k n_i π_b, L_ai=(C_ai/t)k n_a π_i; C_ab>1 and all C≤Cmax=1+δ(1+η). Cancel positive factors to obtain n_a≤κ Σ_J n_i and π_b≤κ Σ_J π_i with κ=r Cmax. The grouped bound gives π_b≤κ Σ_J min(π_i,s0 n_i) at s0=π_b/n_a. For s≤s0, masses at s at least (s/s0) times those at s0; for s≥s0 use monotonicity. Hence min(s n_a,π_b)≤κ Σ_J m_i(s), and min(m_a(s),m_b(s))≤same. Exact grouping before minimum is necessary.

Sort S by strictly increasing W. Consecutive endpoint open price intervals disjoint. Below threshold s charge lower endpoint price mass using π bound; above s charge higher endpoint branch mass using n bound times s; one bracketing pair (if present) charge min of its masses. Entire left sum is M_S(s)−m_rep(s), where rep is highest below or lowest above with larger mass if both exist. Entire right sum ≤κ M_T(s) by disjoint target-label intervals. All-below/above and singleton cases trivial. Sum S using its cyclic +π/2 successor as T, each target counted once. This gives stated simultaneous concentration and does not assume normalized price spread bounded. Neither exact same-axis side balance nor cyclic first/last angular obstruction is inferred.

## Integer branch and cross-cap rate

Choose a cluster S of size m≥2 and any orthogonal T. Increasing W labels S_1,…,S_m. Unique target T label x between S_j,S_{j+1} gives n_{S_{j+1}}≤κ n_x. For j≥2 there is also a preceding unique T label x′ between S_{j−1},S_j. They are consecutive in T, with S_j the unique S target between them, so n_x≤κ n_{S_j}. Therefore
 n_{S_{j+1}}≤κ² n_{S_j}, every j=2,…,m−1,
including last step (no following T needed). Since n_{S_m}≥1 integer, n_{S_2}≥κ^(−2(m−2)), interpreted as n_{S_2}≥1 for m=2. Take unique x in the FIRST interval S_1,S_2. Thus n_x≥n_{S_2}/κ≥κ^(−(2m−3)). The actual cross x→S_1 is strictly active because W_x>W_{S_1}, and its normalized route coefficient is
 B_{x,S_1}=C²/t−t=δ ℓ(2+(δ/t)ℓ) ≥2δ λ.
The actual cost of this one directed route, k n_x B_{x,S_1}, is ≤ remaining source-S_1 cap≤1, giving 2δ λ k n_x≤1. Substitute the lower branch size to conclude exactly 2 λ k δ≤κ^(2m−3). No own-rank or k boundedness, and no equality assumption about global unit caps are needed. Separately own cost gives n_x min(n_x,k) δ(2−η)≤1, a weaker/alternative source bound.

Every ordinary CP gap in rank2 requires ≥5 actual positive-price labels: otherwise rank L≤m_total−2≤2 by GL=0 and rank≤2 CP equality (known #1524). With four nonempty clusters, ≥5 means at least one m≥2. Thus δ k→0 along every such near-unit CP-gap escape and the rate applies to maximal cluster count. It is a genuine quantitative necessary physical obstruction without reciprocal partners; we have NOT proved it rules out the possible exponentially fast δ→0 regime.

Exact supporting replay is combinatorial/rational, not actual complete optimizer construction. No native proof or full RT claim.
