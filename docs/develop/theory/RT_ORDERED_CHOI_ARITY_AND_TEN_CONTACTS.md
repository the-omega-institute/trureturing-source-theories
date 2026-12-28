# RT higher ordered Choi arity: exact pair/triple contacts and an anchored ten-contact 4-label row

Dec 29 2026. New result beyond the joint full-support/quadratic-count family #1464 and sharp ternary #1460. For arbitrary ordered row arity, a common Choi-derived triangular matrix has complete actual gate and exactly one contact per pair and per triple, NO larger support. A new exact two-row four-source incidence instance forces all SIX pair types and all FOUR triple types in its higher-arity row, i.e. TEN distinct contacts on that row, and additionally all four anchor contacts: total minimum FOURTEEN. This is stronger than the earlier pair-only four-label count, not a repetition of clone+quadratic support. We do not claim this is the worst-case universal n4 count (general stationary-flow upper13 per row). Actual positive finite incidence model, written strong dual, source of prior Choi positivity credited by #1460; elementary cubic identity there sufficient.

## 1. Arbitrary arity ordered row exact full gate and contact classification

For rational or real r∈[99/100,1), define D0=r²−r+1,a=(1−r)²/D0,t=r⁴/D0,U=1/(r²D0), Mii=1+a, upper Mij=U for i<j, lower Mji=t. Let B=M−tJ≥0. Every ordered three-label principal block is exactly the previously proved triangular gauge form of generalized Choi family (#1460): elementary polynomial positivity and complete four-type classification there (three pair, one triple, no singleton). Every smaller principal face inherited.

For arbitrary ordered positive support of normalized p, full row gate equivalent to f(p)=Σ p_i/(Mp)_i≤1 by Cauchy as in prior actual row resolvent. Let C=U−t and D=1+a−t (here D differs from D0). Then
 (Mp)_i=t+C·(sum p_j over j>i)+D p_i.
If p,q are two consecutive positive masses in order (possibly separated by zero entries), let b0=t+C·sum masses strictly after q. Replacing these two positive masses by their sum at either endpoint and zero at the other leaves all other positive-index denominators unchanged. Their original split contribution minus merged contribution is exactly
 p/(b0+C q+D p)+q/(b0+D q)−(p+q)/(b0+D(p+q))
 = p q[−b0(C−2D)+D²(p+q)]/[(b0+Dq)(b0+Cq+Dp)(b0+D(p+q))].
All denominators strictly positive. Exact identities D=(1−r)(r+2), C−2D=(1−r)²(r²+3r+1)/r²>0, and
 t(C−2D)/D²=r²(r²+3r+1)/[(r²−r+1)(r+2)²]>1/2,
the last by lower bound (.99)²((.99)²+3(.99)+1)/9>1/2 (exact rational). Hence whenever p+q≤1/2, numerator strictly negative since b0≥t. If current support has ≥4 positive labels, choose its first four consecutive positive masses and the two disjoint adjacent pairs among them. Their total≤1, so one pair has sum≤1/2. Merge it; f strictly increases and support size decreases by one. Iterate until ≤3 positives, where f≤1 by known ternary gate. Thus f(p)<1 for every ≥4-support p, and ≤1 globally; exact full gate for arbitrary arity, not inferred from numerical grid. Tight probability pair has unique q given p and must have support size2 or3. Every pair support has unique normalized type from positive diagonal binary equality; every triple has unique full-support type by exact #1460 classification. Conversely every pair/triple type true tight by face positivity. Hence the complete finite contact set consists of exactly binom(N,2)+binom(N,3) distinct normalized types, arbitrary N≥3.

For homogeneous amplitudes convenient scale all product z_i=x_i y_i=1 on selected support. On a pair i<j, choose source squared amplitudes (1,r³), destination (1,r^-3), so N_ij=r³,N_ji=r^-3, diagonal1. On a triple i<j<l choose source squared amplitudes (1,r²,r⁴), destination (1,r^-2,r^-4), so upper N consecutive r², long r⁴, lower reciprocals, diagonal1. These exactly arise by transforming base Choi contacts with h=(1,r^-2,r^-4) inside each triple. Every contact L_ij=1 for all selected labels, zero otherwise. These homogeneous moments can be normalized to true probability pair by dividing source/destination squared masses and absorbing product norm into weight.

## 2. Four-label target moment matrix full rank

Take N=4, r=999/1000, target row physical n=(1,2,4,6), k=1, all route costs Cij=n_i. Let contact types ordered lexicographically as six unordered pairs (01,02,03,12,13,23) then four triples (012,013,023,123). Form 10×10 matrix A(r) mapping homogeneous contact coefficients to target moments at diagonal coordinates (00,11,22,33) then upper pairs lexicographic. Each entry 0 if coordinate label absent; diagonal1 if present; offdiagonal pair coefficient r³; triple consecutive r², triple long r⁴. Exact symbolic determinant:
 det A=r^14 (r−2)(r²−r+1)²(2r²−3r+4)≠0
for r∈[.99,1). Polynomial equality verified independent exact symbolic expansion. Thus for any fixed input prices at this row, all active diagonal/upper moment targets determine UNIQUE homogeneous coefficients. We will force a specific price ray using a second actual row, not assume prices fixed in advance.

## 3. Shared exact price anchor and all ten positive weights

Use the sharp ternary base unit-branch supplier generalized r formulas of cloned theorem #1464, base n^0=(1,2,3), base u=1, pair weights s:
 s01=(6r⁶−3r⁴−3r³+2r²+r−1)/[3r(1−r)(2r³−1)(r²+r+1)],
 s12=(r+1)(3r²−r−1)/[3r(1−r)(r²+r+1)],
 s02=(3r⁵−2r²−r+1)/[3r(1−r)(r²+r+1)].
Base price vector π^0=(1+s01+s02,(1+s01+s12)/2,(1+s12+s02)/3) positive. Its exact law and unique price ray proven for all r≥.99 in #1464.

Anchor row clones this base ternary with m=20, group order of four physical labels g=(0,1,2,0), physical branching n^anchor=(17,40,60,3), k=1, so group branch sums 20,40,60. Clone fractions w=(17/20,1,1,3/20). Each anchor effective M^anc_ij is base triangular M_{g(i),g(j)}, including within-group Mii=1+a. Full gate by group sums+Cauchy, anchor positivity and exact optimal moment prices as prior clone theorem. Shared actual price ray
 π=((17/20)π^0_0, π^0_1, π^0_2, (3/20)π^0_0)/20.
Let πtilde=20π. For exact target diagonal/upper prices, solve A(r) λtilde = v where v_{ij}=n_i πtilde_j on those ten coordinates. Define λ=λtilde/20 to match actual shared π. Because A invertible, this is exact rational definition, not numerical fit. At r=999/1000 exact rational computation verifies λtilde in strict intervals, in contact order above:
 (135,136), (34,35), (12,13), (145,146), (62,63), (173,174),
 (63,64), (24,25), (13,14), (13,14).
All ten coefficients strictly positive. The same exact replay verifies all reverse lower-route Nji<π_i n_j, every upper and diagonal exact, so valid target law. Every selected contact true tight as §1, hence exact row moment equality.

Combined cap for each physical source across target and anchor defined by exact spending sum. Rational vector:
 Γ=(62979/1000000,83839104979/332667000000,63220626097/110889000000,119755164967/998001000000),
 all in (0,3/4). Both rows share positive prices above; aggregate all homogeneous contact moments and normalize by combined total ΣN. Exact tight energy and active-price equality imply total ΣL=tΣN+Σπ Γ. Thus normalized full product-law dual reaches feasible candidate t, proving actual global optimum. Explicit 10 target +4 anchor types attain.

## 4. All-optima minimum fourteen, ten on higher-arity row

Consider ANY exact maximizing finite product-law certificate of this two-row network with any nonnegative source prices and weights. Some price positive by normalization. Every own route positive Bii (including anchor), so anchor row active. Exact anchor clone grouping and same-type positive route price constraints as #1464 force its grouped moments to give a maximizing base ternary law (normalize row separately for this implication only; actual global law remains globally normalized). Four base coefficients uniquely proportional, all positive, clones split by branch fractions. Hence all four physical sources positively priced, global vector π is forced to the ray specified above, and four anchor contact types mandatory. In the target row all positive upper and diagonal allocations force moment target v at this same π ray. By §1 no ≥4 support contacts and exactly the ten allowed pair/triple types, no singleton, no other normalized types. By invertible A, total coefficients by type uniquely proportional to λ; all strictly positive, so every maximizing law contains ALL SIX pair contacts and ALL FOUR triple contacts on this row. Count at least ten target plus four anchor, exactly14 global minimum, attained by exhibited law. This is all-price global necessity, not merely compression preserving one chosen price pattern. It exhibits exact non-pair support and count surpassing binom(4,2), with integer branching and rational interior remaining caps.

General ordered gate theorem supplies a finite pair/triple contact law cone for arbitrary arities. The sharp ten-contact result is scoped to this constructed n4 row in coupled optimum; we do not claim 10 universal upper for all arbitrary 4-label rows. No unrestricted RT/CPTP native conclusion. Independent full mathematical audit PASS. Author exact symbolic determinant/merge identity and rational weight, cap, route-price and energy replay EXIT0. Separate independent exact squared-amplitude replay verifies all ten unique positive target weights, 16 target +16 anchor route-price comparisons, shared price/caps and joint normalization. Both exact replays in [experiments #4073](https://github.com/the-omega-institute/trureturing-experiments/pull/4073), exact head 1faf867e0af4012112f62afeb65e675568450608.
