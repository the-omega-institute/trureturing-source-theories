# RT six reciprocal axes with no cross-axis floor: exact log-gain obstruction

<a id="generic-v1"></a>

Dec 30 2026. Separate extension of universal planar residual atom arity and orientation/radial monotonicity in source-theories #1632. Actual protected source and native suppliers as there, in particular #1625 full five-axis exclusion, #1599 reciprocal normalization, #1610/#48006 literal price/gauge order, #48035 exact ordered route triangle and duplicate midpoint, reciprocal radial support from #1625. This theorem is an exact finite certificate with rational Farkas multipliers, not a numerical LP conclusion.

## Scope

Assume a genuine rank-two PSD no-both-active optimal row on positive-price support, every nonzero feature has a reciprocal antipodal partner, and exactly SIX distinct unoriented nonzero axes. Suppose NO cross-axis pair has C_ij=t (opposite signs on the same axis still have the required floor). Then no such actual row exists, at any branch ranks or reciprocal magnitudes, with or without additional zero-feature labels.

Indeed any duplicate signed class would force a genuine duplicate-pair contact with two distinct companion rays at mutual C=t, by #1619/#48035's actual duplicate lemma, contradicting the no-cross-axis-floor assumption. Hence every sign class is a singleton, twelve nonzero label classes in total. Every distinct nonorthogonal cross-axis pair is strictly above t and forces genuine co-contact. Orthogonal cross-axis pairs are not required in the residual certificate because they could co-contact via paired axes.

This proves every surviving six-axis actual reciprocal row in this scope must contain some cross-axis floor pair (and #1625 radial adjacency requires the appropriate positive reciprocal rays to be consecutive). It does not exclude six axes with cross-axis floors, nor arbitrary higher axes. It does not improve the necessary six-axis/thirteen-label local positive-zero rank-two CP-gap bound, but excludes the entire no-cross-floor geometric branch.

## 1. Complete angle and candidate atom orders

The 6-variable normalized angle grid with denominator six is complete by the same integer difference-constraint proof as #1619: take x0=0<⋯<x5<2 with integer strict/weak differences comparing to 1; every feasible simple cycle has integer total at least1 if strict, and at most6 edges; tighten strict constraints by1/6, no negative cycle, shortest-path grid solution. Thus enumerate integer grid 0<a<b<c<d<e<12 comparing differences to6. There are exactly 99 distinct angular sign panels (32 strictly nonorthogonal, 67 with orthogonality).

For any actual forced nonorthogonal cross-axis pair there can be no paired axis in the atom (#1599), no duplicate sign by no-floor assumption, and at most four distinct rays by the universal arity theorem. Thus necessary candidate residual ray supports have size three or four, no antipodal pair, and every cyclic gap less than six; exact enumeration gives 160 supports (40 triples, 120 quadruples). An actual atom has all cross coefficients C>t due no-cross-floor assumption; its gauge order is strict (all true co-supported distinct labels here non-floor), induced by global W order; any W ties outside such supports can be broken arbitrarily in one total ordering.

Enumerate candidate atom price orders. For each ordered triple a,b,c:
- C_ac≥max(C_ab,C_bc), and both inner≥1 imply outer>1, hence the sign-category constraints of #1625.
- All three pairs strictly above t, so outer C strictly exceeds both inners, ruling out outer=1 with an inner=1, since these coefficients would be equal.
- By the radial same-semicircle monotonic lemma in the universal arity note, the outer pair cannot be angularly farther on the same semicircle of either endpoint than the inner label.
For four-ray atoms the separated determinant orientation relation from that note requires det(w_a,w_b) and det(w_c,w_d) to have the same sign when a,b,c,d are price ordered. These sign/direction tests are exact integer comparisons on the angular ray ordering, not numerical trigonometry.

For every forced strict nonorthogonal pair, require at least one candidate atom price order containing it that is a subsequence of a global twelve-label total price order. Because all labels singleton, every candidate's internal order imposes its exact predecessor conditions. Search the global order by prefix; when adding a label, remove candidate alternatives requiring an unplaced predecessor for it. If any requirement loses every candidate, prune the prefix. Count completions by factorial of unplaced labels. Simultaneous relabeling of all rays by antipodes i↦i+6 modulo12 preserves all dot categories, angular interval order, determinant signs and mandatory support/order requirements in this no-cross-floor branch. Thus it is enough to count orders with label0 preceding label6. This symmetry is of the necessary finite relaxation, not a physical assertion on W. Every arbitrary tie extension of an actual order maps to some viable abstract representative.

There are exactly 12!/2=239,500,800 orders per angular panel, 23,710,579,200 across all99 panels. The exact search prunes 23,710,579,020 orders in 163,532 disjoint dead prefixes, exploring 27,609 prefix nodes. Precisely 180 price orders in 12 panels survive the discrete sign/orientation relaxation. These are NOT actual feasible rows; the next step eliminates every one.

## 2. Global exact linear log-gain necessary constraints

For each pair a,b from distinct axes define r_ab=log(C_ab/t)/(-log t). Since 0<t<1 and cross-axis C>t, each r_ab>0. If dot positive then r_ab>1, if orthogonal then r_ab=1, and if dot negative then 0<r_ab<1. Actual ordered gauge triangle C_ac=C_ab C_bc/t gives the EXACT linear equality
r_ac=r_ab+r_bc.
These r values are global signed-feature pair quantities, shared across all co-contact atoms; no assumption of a single global gauge potential is made.

For each of the 180 discrete surviving total orders and each required strict nonorthogonal pair, list the candidate ordered supports containing it and compatible with that precise total order. At least one is actually realized if an actual row exists. Any ordered triangle present in EVERY candidate support for that requirement must therefore satisfy its exact linear equality. Take the union of all such mandatory triangle equalities (not arbitrary choice of a candidate support). Add all exact orthogonality r=1 constraints. Add the sign-category strict lower/upper bounds. Finally, radial same-semicircle monotonicity yields r_near>r_far for every signed ray center and same-side ordered pair with near angular distance strictly smaller than far, even when not co-supported, because the dot inequality was global radial support.

Introduce a nonnegative variable epsilon for all strict inequalities (positive r≥1+epsilon, negative epsilon≤r≤1−epsilon, monotone r_near≥r_far+epsilon). An actual row would satisfy these for some positive epsilon, because finitely many strict comparisons hold; the relaxation allows epsilon=0. All r variables nonnegative. Thus every actual survivor would yield a vector x≥0 satisfying the rational system E x=e and U x≤b, where each row has integer coefficients and named geometric meaning.

## 3. Exact rational infeasibility certificates for all 180 orders

For each survivor the attached certificate supplies rational equality multipliers y (free sign) and nonnegative inequality multipliers z such that
Eᵀ y+Uᵀ z≥0 componentwise, and eᵀ y+bᵀ z<0.
Then for every x≥0 the left inner product is nonnegative. But on a feasible x,
(Eᵀ y+Uᵀ z)·x=eᵀ y+zᵀ Ux≤eᵀ y+zᵀ b<0,
a contradiction. This does not rely on strict optimization tolerances (epsilon=0 is allowed and still infeasible).

The sparse multipliers were initially discovered using SciPy/HiGHS linear feasibility on the exact-integer row data and then rationalized. The proof and public verifier do NOT use floating results or the optimizer: the exact rational identities and inequalities above are verified by BigInt fraction arithmetic. Every named equality in a certificate is checked independently to be an actual mandatory support intersection or exact orthogonality; every named inequality is checked against the relevant signed category or global radial angle order. The verifier reconstructs the full angular/support order search; every surviving order must have a listed certificate, and every certificate must be used exactly once. Thus the numeric discovery is logically irrelevant once exact multipliers are verified.

All 180 surviving orders have valid rational Farkas certificates (1,212 nonzero equality terms and 1,118 nonnegative inequality terms in aggregate). Zero survivors after exact certificate verification. Together with the complete disjoint order count, this excludes every angular panel and total order in the six-axis no-cross-floor branch. Replay the companion experiments verify.js; certificate data certificates-1.json and certificates-2.json. In a checkout save these three together as verify.js, certificates-1.json and certificates-2.json and run node verify.js. This self-contained exact verifier uses all 180 sparse rational certificates, no optimizer. No numerical approximation is needed for reproduction.

This is a scoped theorem only. Six-axis configurations with one or more cross-axis floors may have duplicate classes and their selected-minimum orders do not identify every actual atom order; this proof intentionally does not extrapolate to them.

Independent nonauthor full mathematical and exact verifier audit PASS: angular difference-constraint grid completeness, antipodal halving/ties, all candidate support filters, prefix count, mandatory common-triple intersections and Farkas signs. Every one of 180 sparse rational certificates was independently verified with 2,330 multipliers and positive denominators, exact 99 panels, 23,710,579,020 pruned orders +180 =99·12!/2 full orders, 1,212 equality terms and 1,118 nonnegative inequality terms, zero survivors. No floating-point premise, numerical discovery not counted. No claim for six axes with floor pairs or unrestricted RT.
