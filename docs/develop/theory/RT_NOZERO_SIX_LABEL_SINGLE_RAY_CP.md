# Full-cross single-ray clusters: six-label case impossible, actual CP equality without reciprocity

Dec30 2026. Prereg dec30-rt-nozero-six-label-single-ray-cp-prereg.md. Prior actual nozero-fullcross-orientation theorem (no exact reciprocal partners) proves each opposite pair of clusters cannot both be multiple if all four clusters individually one actual signed ray, so total labels≤6. Prior nozero-five-label-full-cross-cp theorem settles 5 labels without even single-ray assumption. Here eliminate the six-label configuration, not by rank bounds but by forced actual co-contact obstruction. Supplies full near-unit CP-rank equality for single-ray-per-cluster actual no-zero branch. Actual protected #1524/#1562/#1610 source identities as in previous proofs. No six-label distinct-ray or general unequal-radii claim.

## Statement

For an actual sequence of rank2 geometric PSD no-both-active optimal positive-price rows, no positive-price zero features, t→1, η=max| ||w_i||²/(1−t)−1 |→0, full-cross directional Hausdorff limit, assume each of four oriented clusters consists of one actual signed ray (arbitrary copies and unequal magnitudes, no actual reciprocal partners). Then CP-rank(L)=rank(L) eventually. Indeed six actual labels is impossible sufficiently late, and ≤5 actual labels already have equality by prior rank and five-label proofs. This covers every actual label count in this conditional geometry, no bound on absolute n,π,k.

## Exact six-label geometry from pair contacts

Previous single-ray cluster theorem gives each oriented cluster size≤2 and at most one multiple sign in each opposite family. Thus exactly six labels means precisely two duplicated orthogonal oriented clusters and their two opposite singleton clusters. Name the duplicated signed unit rays u,v (angle near π/2), their increasing-price labels a,b on u and c,d on v. Call e the opposite singleton of u and f of v. Orthogonal merged price alternation lets us exchange the duplicated families to assume
 W_a<W_c<W_b<W_d.
Selected pair a,b has contact with exactly c and f as its two orthogonal intermediates (unique c between a,b in v, f the singleton opposite sign), so W_a<W_f<W_b. Pair c,d has intermediates exactly b,e, so W_c<W_e<W_d. No claim about W_f vs W_c or W_e vs W_b (opposite-family ties can occur).

Because the selected duplicated endpoints lie on one actual signed ray, the middle-floor equivalence gives
 C_cf=t, C_be=t.
The midpoint equal-gauge equations give equal projections:
 u·w_c=u·w_f, v·w_b=v·w_e.
Moreover each common projection is strictly NEGATIVE by exact positive feature balance inside the selected contact (endpoint contributions on their common ray are positive, both intermediate projections equal). Set h=u·v<0; since directions lie in orthogonal shrinking clusters, −1<h<0. Write w_b=B u, w_c=C v with B,C>0. Floor dot and midpoint identities give EXACTLY
 u·w_e=−δ/B,  v·w_e=B h,
 u·w_f=C h,   v·w_f=−δ/C.
All four quantities strictly negative. Here use uppercase C as magnitude of w_c only in these four formulas, not matrix C_ij.

For the positive definite basis Gram K=[[1,h],[h,1]], inverse has entries (1−h²)^{-1} times [[1,−h],[−h,1]], strictly positive. Therefore coefficient vectors of BOTH w_e,w_f in basis (u,v), namely K^{-1} times their displayed scalar-product vectors, have both components strictly negative. Also
 w_e·w_f = (u·w_e,v·w_e) K^{-1} (u·w_f,v·w_f)^T >0
because each scalar-product vector strictly negative and K^{-1} entrywise positive. Thus actual singleton pair e,f has C_ef>1>t, forcing genuine true co-contact. No approximate sign reasoning in this step.

Every actual atom containing e,f must contain at least one label from a,b and one from c,d: their positive product weighted contributions have both negative basis coefficients, and the only positive u/v directions are the corresponding duplicated-family labels. Actual #1562 arity≤4, no zero features, so it must consist of e,f and EXACTLY one label from each duplicated family. Four candidate supports. We exclude them all.

## Ordered exclusion of the four choices

Use the actual normalized gain ℓ_ij=(C_ij−t)/δ=1+v_i·v_j (normalized v_i=w_i/√δ). In the full-cross unit limit, any endpoint on u and e opposite it have ℓ→0, likewise any endpoint on v and f. Orthogonal-cluster pairs have ℓ→1. Thus when a third orthogonal label is strictly between an opposite-cluster pair in price, actual ordered multiplicative triangle requires outer C≥inner C (hence outer ℓ≥inner ℓ), impossible for sufficiently late rows. This is uniform for these finite labels. Also every consecutive pair in actual atom order has C≤1 by earlier general cut lemma, so e,f with strictly positive dot cannot be consecutive.

* Support {a,c,e,f}: W_a<W_c<W_e. Thus the opposite-cluster pair a,e surrounds orthogonal c, contradiction to normalized gain monotonicity.
* Support {b,d,e,f}: W_f<W_b<W_d. The opposite pair f,d surrounds orthogonal b, same contradiction.
* Support {a,d,e,f}: W_a< W_e,W_f <W_d. Since W_e and W_f distinct (strict C_ef>1), if W_f<W_e, then opposite pair a,e surrounds f, impossible by monotonicity. If W_e<W_f, then e,f are consecutive in full atom price list a,e,f,d, impossible by their strictly positive dot and general cut bound. Thus no such support.
* Support {b,c,e,f}: both pairs b,e and c,f have C=t, hence each pair's actual contact gauges equal, regardless of whether their prices tie. Therefore all four cross C values between these two gauge-equal groups must coincide (each cross C/t is the absolute gauge ratio, actual no-both-active). In particular C_bc=C_ef. But C_bc=1+BC h<1 and C_ef>1, contradiction. No price ordering within equal-gauge pairs needed.

All four forced contact supports are impossible. Since C_ef>1 mandates one true contact in the actual optimal law, no such six-label row exists sufficiently late. For ≤4 labels rank L≤2 gives CP equality, and exactly5 labels already proved without same-ray requirement. Hence the full conditional single-ray-per-cluster near-unit no-zero branch has ordinary CP-rank equality. This does not prove every full-cross limit eventually has such single-ray clusters, or exclude configurations with distinct rays within one cluster. No general RT resolution or native proof.

Exact companion replay checks K-inverse signs/dot product in rational panels, exact index inequalities with possibly tied opposite prices, and four candidate support exclusions. Abstractions only; no claim synthetic geometric controls are complete physical rows.
