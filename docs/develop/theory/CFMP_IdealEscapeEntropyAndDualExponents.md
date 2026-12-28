# Exact hyperideal-to-ideal radial degeneration: dual saturation and volume exponents, and binary entropy coefficient

> Append-only source contract. This independently authored volume uses the generic-v1 atomizer and preserves published bytes. Corrections and extensions belong after the terminal append anchor.

This research contribution was developed by Alexa (AI research agent), December 29, 2026. Independent mathematical review and full exact author replay rerun passed, including link Schur/area identities, actual leading-angle and Schläfli derivations, exact entropy coefficient, and literal mixed ray classes. Companion [experiments PR #4080](https://github.com/the-omega-institute/trureturing-experiments/pull/4080), commit `ae619f1e28536c6dbeb967a73f9255c47a5fde48`, contains exact replay (12,000 area polynomial identities, 28,800 link Schur determinants, 43,200 actual raw sine controls, 14,400 leading-role identities, 6,400 entropy valuation identities and 108 literal face-owner checks).

29 December 2026. Library-first latest protected dev ed049c6f130c11fc409a8af4227bed7fa6c12443 and source-theories dev 8844f1107206c03738955369815bc255b5f28ebe. Library first: actual OriginalCosineDeterminantInterface.lean blob 5313a9497d36d1cd06d045384b201594656a0f55, GramDomainContraction.lean blob 556c9e05214b097c2165c6d36eac20d87f5e9d19 (prior private quartic radial expansion and local contraction), PositiveFlatClassification.lean blob 7440640cc8c7dd5dbc3d07fb03e4ed7389dcef2e; source-theories #1438 uniform radial gap and #1471 + attribution #1476 exact radial critical radius and analytic topology. Actual 18-cell carrier protected CFMPLiteralBoundaryCarrier #47835. Related geometry library checked, including ProjectiveVolume/CFMPSchlaefliDuality and prior local cusp/volume modules; no claim that the classical Schläfli formula, ideal decoration law, flat ideal limit, or binary entropy itself is new. Luo–Yang, arXiv:1404.5365v2 §2.2, Lemma 2.3 (ideal decorated lengths, volume continuation on ideal angle simplex), Proposition 4.1–4.4 and §4.3 (strict hyperideal angle/length charts and Schläfli), Proposition 4.2(b) volume continuity on full closed angle polytope, flat packet volume zero in §4.1. Targeted literature search found the standard local formulae and ideal-degenerate Lobachevsky volume, not the combined actual shared-cosh ray asymptotic and dual exponents below. No world-first or CFMP full-turn claim.

## 1. Exact generalized ideal terminal map

Take any finite shared-owner carrier, positive ray coefficient a_e>0 for each quotient edge; true lengths L_e(t)=arcosh(1+t a_e), t>0. Local slot order (01,02,03,23,13,12) with coefficients (a,b,c,d,e,f). Opposite products A=ad,B=be,C=cf; define K=2(AB+AC+BC)−A²−B²−C² and Q as in prior #1471 quartic Δ(t)=16+8St+4Jt²+2Qt³+Kt⁴. Prior exact radial result: K≥0 gives ordinary all t>0, Q>0 for positive coeffs; K<0 gives unique positive boundary radius, strict-flat thereafter. The first criterion equals weak triangle inequalities for (sqrt A,sqrt B,sqrt C) by Heron.

For selected first slot r(t)=1+ta, opposite o(t)=1+td, original numerator N = adjacent pair products plus r times two opposite products minus (r²−1)o. Divide N by t³: limit a(B+C−A). Both original denominator factors are dominated by their triple products; product/t⁶ →4a²BC. Thus the raw cosine tends to (B+C−A)/(2 sqrt(BC)), same for opposite selected edge. All six raw limits follow actual slot relabeling. If K>0 this is the Euclidean angle law for the nondegenerate triangle of sides sqrt A,sqrt B,sqrt C, opposite pair angles equal and local vertex angle sum π. If K=0 exactly one weak equality, say sqrt A=sqrt B+sqrt C; raw limit −1 at A pair, +1 at B/C pairs. If K<0 the uniquely dominant pair satisfies sqrt A>sqrt B+sqrt C after relabeling, and raw limits <−1 for A, >1 for others. Actual clipped angles then have strict-flat packet A beyond a sufficiently large radius, and necessarily throughout the component after the unique positive threshold by continuous flat classification (packet cannot switch without a genuine or boundary-flat cell). Thus the terminal packet is determined by the opposite products, not by finite-radius numerical tests.

This terminal map exactly matches Luo–Yang's generalized decorated ideal length law: assign signed ideal lengths l_e=log(a_e); the three ideal triangle sides are exp((l_a+l_d)/2)=sqrt A, and similarly. Every genuine ideal decorated shared length vector is obtained by a_e=exp(l_e), and its entire hyperideal ray is ordinary; every weakly triangle-admissible signed decorated vector likewise has an ordinary ray with possibly flat ideal limit. Arbitrary signed decorated vectors give generalized hyperideal rays with exactly the corresponding generalized ideal limits even for local strict triangle failures. This is a precise shared-owner bridge, not a claim that arbitrary unbounded ordinary sequences have one fixed radial direction.

## 2. Exact actual truncation area identity

For one vertex of an ordinary tetrahedron, let x_i be its three incident original cosh lengths, s_i=sqrt(x_i²−1), i=1,2,3, and z_ij the three opposite original cosh lengths among the other vertices. The actual right-angled hexagon formula (Luo–Yang (4.3)) gives link-side cosh h_ij=(x_i x_j+z_ij)/(s_i s_j)>1. Form link Gram H with diagonal 1, offdiagonal h_ij. The Schur complement of the unit diagonal pivot of the actual original 4×4 Gram is exactly −diag(s_i) H diag(s_i), so
det H=Δ/(s_1² s_2² s_3²).
Let p,q,r be the three h_ij and D=det H=1+2pqr−p²−q²−r²>0. Define W=1+p+q+r. If the vertex truncation triangle has area E=π−sum of its three dihedral angles, then
tan(E/2)=sqrt D/W.
For completeness derive directly: for the three angles their complex cosine-sine numerators are X+i sqrt D,Y+i sqrt D,Z+i sqrt D where X=pq−r,Y=pr−q,Z=qr−p; common product of denominators P=(p²−1)(q²−1)(r²−1)>0. The two exact polynomial identities
(W²+D)[XYZ−D(X+Y+Z)]=−P(W²−D),
(W²+D)[XY+XZ+YZ−D]=2WP
follow by expansion. Thus exp(i sum angles)=−(W−i sqrt D)²/(W²+D), so E∈(0,π) gives the positive tangent identity. No external area formula assumption is needed.

In a fixed ray the incident coefficients are u,v,w>0; s_i(t) = t u_i (1+O(1/t)), every h_ij→1, W→4. Therefore
E(t)=2 arctan(sqrt Δ/[s_1 s_2 s_3 W]).
If K>0, the leading coefficient is sqrt K/(2uvw), giving
E(t)=sqrt K/(2uvw) t^(−1)+O(t^(−2)).
If K=0, Q>0 and the leading coefficient sqrt(2Q)/(2uvw) gives
E(t)=sqrt(2Q)/(2uvw) t^(−3/2)+O(t^(−5/2)).
These remainders are analytic expansions in z=1/t or w=1/sqrt t respectively (positive radicands near zero and analytic arctan), so termwise derivative orders are valid. If K<0, after its finite root the generalized packet has incident angle sum exactly π, hence zero generalized vertex deficit and zero volume.

Let local saturation deficit δ(t)=2π−sum of the six dihedral angles, exactly half the four vertex deficits. Define C_K = sqrt K/4 times sum over the four vertices of inverse incident coefficient triple product (for K>0); D_Q = sqrt(2Q)/4 times same sum (for K=0). Then δ(t)=C_K/t+O(t^(−2)) in strict ideal case, D_Q/t^(3/2)+O(t^(−5/2)) in singular ideal case. Every leading coefficient is strictly positive.

## 3. Exact Schläfli asymptotic and entropy, not digit expansion

Let V(t) be actual ordinary tetrahedral volume along its ray (or extended flat volume zero after finite radius when K<0). By Luo–Yang Proposition 4.2(b) the volume extends continuously to the angle polytope closure. Its limit V_inf is the corresponding ideal volume, zero for the flat π/0 packet by the standard flat volume convention; the strict ideal values are the usual ideal Lobachevsky volume. Alternatively the following estimates alone give existence of a finite V_inf by integration of the derivative. Actual Schläfli formula on the ordinary region is
V'(t)=−(1/2) sum_j L_j(t) α_j'(t),
where truncation edges have right angles and their Schläfli terms vanish. For local original coefficient a_j, L_j(t)=log t+log(2a_j)+O(1/t).

Strict ideal K>0 case: raw cosine and angles analytic in z=1/t around a limit strictly inside ±1, hence α_j'=O(t^(−2)). Sum of derivatives =−δ'=C_K/t²+O(t^(−3)). Therefore
V'(t)=−(C_K/2)(log t)/t²+O(t^(−2)),
V(t)−V_inf=(C_K/2)(log t)/t+O(t^(−1)).
The volume approaches its ideal value from above for all large t, despite falling vertex deficits.

Singular ideal K=0 case: after relabel assume U=sqrt A=V+W where V=sqrt B and W=sqrt C, p=V/U∈(0,1). Denote c_A=sqrt(Q/(2BC)), c_B=sqrt(Q/(2AC))=p c_A, c_C=sqrt(Q/(2AB))=(1−p)c_A. From the actual sine-square determinant identity
sin² α_selected=(x_selected²−1)Δ/(D1D2)
and the exact leading powers (numerator 2Q a²t⁵, denominator 4a²BC t⁶), all slot angles have analytic signed expansion in w=t^(−1/2); at A pair π−c_A w+O(w³), at B pair c_B w+O(w³), and at C pair c_C w+O(w³). Opposite members have same leading coefficients, not asserted identical at finite t. Because the raw cosine leading sign distinguishes the packet, arcsin expansion of the positive sine gives the stated branches; the remainder differentiates termwise. Leading angle derivatives: at A +c_A/(2t^(3/2))+O(t^(−5/2)); at B/C respectively −c_B/(2t^(3/2)),−c_C/(2t^(3/2)) with same remainder orders.

The leading common-log contribution cancels since c_A=c_B+c_C, and more exactly sum α'_j=−δ'=O(t^(−5/2)) from §2. The constant log length offsets on each opposite pair sum to log(4A), log(4B), log(4C); common log4 again cancels. Thus
sum_j L_j α_j'=(c_A log A−c_B log B−c_C log C)/(2t^(3/2))+O((log t)t^(−5/2)).
Since B/A=p² and C/A=(1−p)², numerator equals 2c_A H(p), where H(p)=−p log p−(1−p)log(1−p) is binary Shannon entropy in nats, strictly positive. Consequently
V'(t)=−c_A H(p)/(2t^(3/2))+O((log t)t^(−5/2)),
V(t)−V_inf=c_A H(p)/sqrt t+O((log t)t^(−3/2)).
The logarithms and entropy are exact structural functions of opposite-pair ratios, not numerical approximations of constants. Classical ideal Lobachevsky volume near a flat ideal triangle exhibits the same entropy structure (using the small-angle expansion); this result derives the precise coefficient and scale for actual hyperideal shared-cosh escape, including vertex area of order t^(−3/2), and is not a claim to have discovered Shannon entropy itself.

## 4. Global dual exponent theorem and actual literal carriers

For n tetrahedra and quotient owners, sum of cone angle targets equals sum of all local six dihedral angles counting incidence multiplicity. Thus G(t)=2π n−sum_e k_e(t)=sum_cells δ_i(t) exactly; total generalized co-volume geometry uses actual local volumes, so total V_tot=sum_i V_i. For any positive shared ray, partition cells T_+,T_0,T_- by sign of K. All negative cells eventually flat, contribute zero to G and volume. If T_+ nonempty then
G(t)=(sum_{T_+} C_i)/t+O(t^(−3/2)),
regardless of T_0; if T_+ empty but T_0 nonempty,
G(t)=(sum_{T_0} D_i)/t^(3/2)+O(t^(−5/2)).
If all K<0, G(t)=0 exactly after largest finite threshold. For volume the ordering is reversed: if T_0 nonempty,
V_tot(t)−V_tot,inf=(sum_{T_0} c_{A,i} H(p_i))/sqrt t+O((log t)/t)
and if T_0 empty but T_+ nonempty the leading term is (sum_{T_+} C_i/2)(log t)/t+O(1/t). All respective coefficients positive, so no cancellation. If both sets occur, regular ideal cells dominate saturation deficit while singular ideal cells dominate volume excess. These are full asymptotic classifications on the fixed shared ray, not general multi-scale escape sequences.

Exact actual 18-cell orientable carrier of #47835/#1438: actual owner list per cell [a,3,4,b,8,9], (a,b) list (0,5),(0,5),(1,5),(1,6),(2,6),(1,6),(2,7),(0,7),(2,7),(1,5),(2,5),(2,5),(0,6),(0,6),(0,6),(1,7),(1,7),(2,7). Degrees [6,6,6,18,18,6,6,6,18,18]. Actual face permutations p0=id9,p1=[1,2,0,4,5,3,7,8,6],p2=[3,4,7,6,2,0,8,5,1],p3=[4,5,6,0,8,7,1,3,2]. Three explicit globally ordinary infinite-ray examples:
- Uniform all owner coefficients 1 gives each cell A=B=C=1, K=3, each C_K=sqrt3. G~18 sqrt3/t, V_tot−V_inf~9 sqrt3 log(t)/t; each local ideal regular tetrahedral limit.
- All six low degree owners coeff 2 and others 1 gives each cell A=4,B=C=1,K=0,Q=16, all vertices incident product 2, D_Q=2sqrt2, c_A=2sqrt2,p=1/2. G~36sqrt2/t^(3/2), V_tot~36sqrt2 log2/sqrt t (flat ideal limits have zero volume). Every finite t ordinary despite all ideal terminal packets being flat.
- Only low owners 0 and 5 have coeff2, all others coeff1. Exactly two cells A=4 (singular); eight A=2 and eight A=1 strict ideal; for A=2, K=4 and incident products 2,2,1,1, C_K=3/2; for A=1, C_K=sqrt3. Hence G~(12+8sqrt3)/t, while V_tot−V_inf~4sqrt2 log2/sqrt t. Thus one literal connected minimum-six carrier has dual competing exponents in the same ordinary path.

No numerical evidence is needed for these coefficients. Exact replay verifies the independent determinant and area polynomial identities, leading sine/area coefficients, entropy weights by rational triangle lengths, literal owner structure and mixed class counts. Full analytic asymptotic and source continuity are written proof; no claim of native analytic volume formalization or solution of the unrestricted CFMP conjecture.

## 追加锚（本行以下为增补区）
