# Exact close-pair orientation and single-ray cluster restriction without reciprocal partners

Dec30. Prereg dec30-rt-nozero-fullcross-orientation-prereg.md. Same actual no-zero/no-lock PSD rank2 near-unit t→1 full-cross hypotheses as dec30-rt-nozero-fullcross-budget-rounds-proof.md. The actual coalescing-pair four-label endpoint and strict endpoint-intermediate result are already proved without reciprocity in dec30-rt-nozero-antipodal-three-cluster-extension-proof.md. Here derive the exact angular orientation from the middle DIFFERENCE separator, avoiding any reciprocal radial inequality. Copies on an actual signed ray are not assumed equal magnitudes.

## 1. Exact middle-floor equivalence

For any same-oriented-cluster selected pair, high W endpoint a, low b, every true co-contact has four nonzero labels a,x,y,b in decreasing gauge-price order (x,y may be tied). The intermediate x,y are in opposite perpendicular clusters, hence w_x−w_y≠0 for sufficiently late rows. All endpoint-intermediate gains strict C>t, and C_ab>1. If C_xy=t, middle gauges equal, so actual ordered quotients give C_ax=C_ay and C_bx=C_by. Thus
 w_a·(w_x−w_y)=w_b·(w_x−w_y)=0.
Both endpoints lie on the same line perpendicular to the nonzero difference and in the same shrinking oriented cluster; they are on the SAME signed ray. Conversely if endpoints are on that same signed ray but C_xy>t, ordered strict quotients give C_ay>C_ax and C_bx>C_by. Thus with B=w_y−w_x,
 w_a·B>0>w_b·B,
impossible for two positive collinear multiples. Hence C_xy=t iff the selected endpoints lie on the same actual signed ray. This proof holds even for unequal endpoint magnitudes and arbitrary copies; it does not assert x,y antipodal or W_x=W_y.

If endpoints are a same-ray pair, both intermediate projections onto that ray are equal by w_a·(w_x−w_y)=0; their common projection is STRICTLY NEGATIVE because in the exact positive balance the endpoints have strictly positive projections and the intermediates each strictly positive product coefficient. Thus both actual intermediate signed directions have strictly negative dot with the selected endpoint direction.

## 2. Exact angular separator, no radial support

For distinct endpoint rays select orientation so high a has angle 0 and low b angle γ∈(0,π/2) (reflect if opposite). By §1 all six gains in the atom are strict C>t and actual ordered gains give w_a·B>0>w_b·B for B=w_y−w_x. Consequently B's angle representative must lie in the OPEN interval (−π/2,γ−π/2): positive dot with a confines it to (−π/2,π/2); negative dot with b then forces angle<γ−π/2. This is exact because feature magnitudes positive, regardless of how tiny γ is compared to their difference. Yet the direction of B tends uniformly to the direction of y and −x (these lie in the same shrinking perpendicular cone). Therefore y must be in the negative-perpendicular target and x in the positive-perpendicular target for sufficiently late rows. Reflection reverses both signs. If endpoints are same-ray copies their angular step is zero, and middle W order may be arbitrary (possibly tied), no resulting sign claim.

Equivalently in the increasing-W list, the lower-priced intermediate in the positive-perpendicular target and the higher-priced intermediate in the negative target forces nonnegative angular step from low to high endpoint (strict for distinct rays); reverse forces nonpositive. In decreasing-W lists, first (higher-priced) intermediate positive and second negative forces nonnegative high-to-low angular step; reverse forces nonpositive. This is the same orientation rule as prior reciprocal price-round theorem but obtained WITHOUT the reciprocal radial wedge, even for arbitrary unequal magnitudes at finite rows.

## 3. Cyclic price starts imply angular monotonicity, not yet a contradiction

As proved in nozero-fullcross-budget-rounds, orthogonal merged lists alternate exactly, so if S starts before T then S_k<T_k<S_{k+1} whenever defined and m_S∈{m_T,m_T+1}. Index inequalities refer to the chosen price direction, and are strict across orthogonal clusters. If four increasing-price first occurrences are cyclic S0,S1,S2,S3 around physical oriented cluster order (or anti-cyclic), the same elementary count chains of prior reciprocal price-round theorem apply:
S0_k<S1_k<S0_{k+1},
S1_k<S2_k<S1_{k+1},
S2_k<S3_k<S2_{k+1},
S0_k<S3_k<S0_{k+1}.
For consecutive S0 pair its two intermediates are S1_k,S3_k with S1_k<S2_k<S3_k (m_S2≥m_S3≥k).
For S1 pair intermediates S2_k,S0_{k+1} have S2_k<S3_k<S0_{k+1} (m_S3≥m_S0−1≥k).
For S2 pair S3_k,S1_{k+1} have S3_k<S0_{k+1}<S1_{k+1} (m_S0≥m_S1≥k+1).
For S3 pair S0_{k+1},S2_{k+1} have S0_{k+1}<S1_{k+1}<S2_{k+1} (m_S1≥m_S2≥k+1).
Thus all four increasing-W angle lists monotone in same direction, nondecreasing for cyclic firsts, nonincreasing anti-cyclic. For decreasing-price firsts (reversed last occurrences) the exact same count and orientation rule yields same monotonic conclusion in decreasing list. This handles unequal counts, copies and possible opposite-family ties without assuming strict order across opposite clusters. Unlike exact reciprocal case, opposite signs need not have identical projective axis offset sets, so no contradiction from their first or last angular ray alone is asserted.

## 4. If all four clusters individually consist of single rays, at most six actual positive-price labels

Assume, in addition to these full-cross hypotheses, that every oriented cluster in a sufficiently late row has just ONE distinct actual signed ray (possibly varying magnitude copies). Suppose one cluster S has at least two labels. Their coalescing pair has middle floor by §1, and its two unique orthogonal target rays both have strictly negative projection on S. If the opposite cluster S′ also had ≥2 labels, its pair would require both SAME target rays to have strictly negative projection on S′. This is geometrically impossible late: the two target rays have angular separation θ→π. If they are exact antipodes no direction can have strictly negative dot with both, already contradiction. Otherwise the directions with strictly negative dot with both form a single open arc of width π−θ→0 (intersection of their negative open semicircles). Both S and S′ would lie there, but their separation→π. Thus at most one of the two opposite clusters in each projective family can have multiple labels. Every family has at least one singleton cluster. Orthogonal price alternation now bounds ALL clusters by 2 actual labels since every cluster has an orthogonal singleton. Consequently totals ≤2+1+2+1=6. This is a distinct conditional strong bound for no-exact-reciprocity single-ray clusters, not a bound for arbitrary distinct-ray clusters. If fewer than5 labels, rank L≤2 and ordinary CP equality as earlier; five or six labels remain. No general near-unit full-cross impossibility or reciprocal exactness claim.

Exact companion replay checks angle-separator signs, strict floor equivalence algebra, angular monotone chains and incompatible negative hemispheres in rational/unit grid controls. No full optimizing construction or finite-grid inference. Written only.
