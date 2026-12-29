# RT analytic exclusion of all equal-reciprocal-magnitude planar rows, arbitrary axes

Dec 30 2026. Actual source-theory suppliers: #1599 reciprocal antipodal features and paired-axis deletion (actual finite row), #1610/#48006 normalized price order, #1619/#48035 duplicate midpoint and ordered triangle, #1625 cross-floor geometry, #1632 universal planar atom arity and radial comparison, #1634 full six-axis obstruction. The adjacent-ray endpoint and orientation theorem (source-theories PR #1637) is used below. This resolves an arbitrary-axis subclass analytically, not a finite seventh-axis enumeration and not unrestricted RT.

## 1. Scope, duplicate elimination, acute adjacent edge

In the genuine finite positive-price support of an optimal recovery row assume M≥t>0, t<1, C_ij=√(M_ij M_ji), G=C−J PSD rank two, δ=1−t, G_ij=w_i·w_j, no bidirectionally active distinct pair, and every nonzero feature has a reciprocal antipodal partner −δ w_i/||w_i||². Add the hypothesis of equal reciprocal magnitudes: EVERY nonzero feature has norm √δ (equivalently all reciprocal magnitudes agree, because reciprocal norm products equal δ). Branch ranks and finite number of axes arbitrary. Assume at least three distinct axes. We prove no such actual row exists. Additional zero-feature labels are permitted.

Every cross-axis C strictly exceeds t: distinct axes have |unit cosine|<1 and all norms √δ. There can be no duplicate signed-ray classes. If two actual nonzero labels share a ray, their mutual C=1+δ>t forces true co-contact. That atom cannot contain their opposite ray, since by paired-axis deletion a paired axis cannot carry an extra third same-axis label. After removing any other independent paired axes and zero features, the residual must still positively balance and include both duplicated labels. Some other co-supported nonzero feature must have strictly negative dot to the common duplicated direction, since a sum of nonnegative dots cannot cancel the two positive contributions along it. It cannot be on the same axis (opposite excluded), so this is a strict nonorthogonal distinct-axis pair; its C>t guarantees the residual atom classification of #1632. A duplicate atom there requires a cross-axis companion pair at C=t (#1619), impossible here. Thus all signed nonzero classes are singleton labels.

The preceding universal adjacent-ray sector exclusion shows every consecutive oriented-ray gap is <π/2 (because ≥3 axes). For each such angular adjacent pair a,b with angle γ∈(0,π/2), the preceding theorem says any actual true co-contact after deleting zero features has four distinct nonzero rays, normalized gauge order a,x,y,b or its reverse, all six C strictly above t, all three consecutive C strictly below 1, and the two intermediates x,y satisfy
  θ_a=0, θ_b=γ, θ_x=π−s, θ_y=π+γ+r,
with 0<s,r<π/2 and π/2<γ+s+r<π. Gauge order can be reversed for the geometric proof (absolute quotients preserved); no actual price reversal or new recovery law is assumed.

## 2. Exact reflection symmetry of the intermediates

Using the actual ordered gauge quotients normalized to order a,x,y,b, let positive successive ratios be U=h_x/h_a, V=h_y/h_x, W=h_b/h_y. Each lies strictly between 1 and 1/t by Section 1. In particular
  C_ay−C_ax=t U(V−1)>0,
  C_bx−C_by=t W(V−1)>0.
By the equal norm dot formulas their ratio equals
  [cos s−cos(γ+r)]/[cos r−cos(γ+s)] = U/W
    = [1−δ cos s]/[1−δ cos r].
The left denominator and numerator are strictly positive by the actual gains, so no division by zero. Factoring cosine differences gives
  sin((γ+r−s)/2) / sin((γ+s−r)/2).
Both half-arguments are positive: each difference was strictly positive and their common factor 2 sin((γ+s+r)/2)>0, with each half-argument in (−π/4,π/2). Thus each is in (0,π/2) and sine is strictly increasing. If r>s, left ratio >1, whereas cos s>cos r gives right ratio <1 since δ>0. If r<s the inequalities reverse. Hence r=s, and U=W because their cosine readouts agree.

Therefore the four features are reflection symmetric about the mid-angle line γ/2: reflection exchanges a with b and x with y (their angle sums are γ modulo 2π), and equal norm means exact vectors exchange. Since γ∈(0,π/2), the endpoint sum w_a+w_b is nonzero and lies on the reflection-even axis; difference w_a−w_b is nonzero and lies on the perpendicular reflection-odd axis. Every even combination of these four features is on the first line, every odd combination on the second. In particular their 4×4 Gram matrix G restricted to the two reversal parity subspaces has rank exactly one in each, not just rank at most one; this follows from these explicit nonzero endpoint sum/difference witnesses, independent of the other group's possible degeneracies. The whole four-feature span has dimension two. This uses literal Euclidean Gram geometry (not a hypothesis of symmetric prices or global row reflection).

## 3. Fixed threshold determines a unique angular gap

For this symmetric atom, write U,V as above, with 1<U,V<1/t. The ordered C entries are
  C_ax=C_yb=t U, C_xy=t V,
  C_ay=C_xb=t U V, C_ab=t U² V,
  C_ii=1+δ=2−t.
The reversal-even Gram block in the (a+b, x+y) pair coordinates, ignoring a common factor 2, has diagonal t(U²V−1), t(V−1), off-diagonal tU(1+V)−2. The odd block in the (a−b, x−y) coordinates has diagonal 2−t−tU²V, 2−t−tV, off-diagonal tU(1−V). Their zero determinants are
 E=t²(U²V−1)(V−1)−[tU(1+V)−2]²=0,
 O=(2−t−tU²V)(2−t−tV)−t²U²(1−V)²=0.
Direct polynomial expansion gives the exact identity
 E+O=−2t(U−1)[t(U+1)+(U−1)V−2].
Because t>0 and U>1, set p=U−1>0 and obtain
 V=2(1−t)/p−t.
The actual strict V>1 implies p<2(1−t)/(1+t)<2. Substituting into E=0 and multiplying by p gives the exact factorization
 p E = (tp+2t−2)[ t(3t−1)p² + (6t²−4t+2)p −4t(1−t) ].
The first factor is −p V, nonzero. Thus p must solve
 P_t(p)=A p²+B p−D=0,
 A=t(3t−1), B=6t²−4t+2, D=4t(1−t).
For every fixed 0<t<1 this polynomial is strictly increasing on (0,2): if 0<p<q<2 then
 P_t(q)−P_t(p)=(q−p)[B+A(p+q)],
 B=6(t−1/3)²+4/3≥4/3,
 A=3(t−1/6)²−1/12≥−1/12.
Since p+q<4, the bracket is ≥4/3−4/12=1>0 (if A≥0 the claim is immediate, if A<0 use A(p+q)>4A≥−1/3). No differentiability, approximation, or extraneous root claim is used. There is at most one allowable p∈(0,2), hence at most one U and V at a given actual t. Existence is supplied by the chosen actual co-contact; no general algebraic root existence is claimed.

Its endpoint positive gain C_ab=t U² V determines cos γ=(C_ab−1)/δ, uniquely γ∈(0,π/2). Its first negative gain C_ax=t U determines cos s=(1−t U)/δ, uniquely s∈(0,π/2). Thus the SAME actual threshold t determines the unique angular edge gap γ and unique intermediate offset s for every adjacent acute angle pair in this row, irrespective of price, branch size, Schmidt rank, or which gauge direction is normalized.

## 4. Global finite extremal obstruction

There are 2m distinct oriented rays for m distinct unoriented axes, every gap strictly acute by Section 1. Every adjacent pair forces an actual atom, and Section 3 forces all of their angular gaps equal. Hence γ=π/m and the full ray set is a regular cyclic grid with index i modulo 2m. The mandatory first geometric intermediate has offset θ_x−θ_a=π−s, with s also independent of edge. Existence of the atom for one edge implies π−s is an integer number of grid steps, say m−l, with l=s/γ a positive integer and l<m/2. Its other intermediate is at offset π+γ+s, i.e. m+1+l steps. Their angular gap is γ+2s<π, consistent with 2l+1<m.

For ANY adjacent edge i→i+1, each actual forced co-contact must include the ray indexed i+m−l and also i+m+1+l (mod 2m): their unique angles were proved in Sections 2–3. Since all signed classes are singleton, these are the actual unique positive-price labels. Every ray is therefore mandatory as first intermediate of some cyclic edge (translation by m−l is a permutation of the complete grid). The actual literal normalized price W_j=π_j/n_j of either intermediate must be strictly between the two endpoint prices by #1610 and the strict gauge order a,x,y,b or its reverse.

Now select a positive-price NONZERO label j maximizing W_j among the finite nonzero support, with any tie convention. Choose the edge i=j−m+l modulo 2m. Its mandatory intermediate equals j, distinct from its endpoints since s∈(0,π/2) and γ<π/2. Actual active co-contact of edge endpoints would place W_j strictly between their two prices, impossible at a global nonzero maximum, including ties. This is a contradiction.

Hence no genuine reciprocal rank-two no-both-active optimal row with at least three nonzero axes can have all nonzero feature norms equal to √δ. The conclusion is independent of number of axes, additional zero labels, and branch rank deficiencies; it requires no assumption of equally spaced directions beforehand. For the actual positive-zero rank-two ordinary CP-gap subproblem in #1634, every remaining gap would require ≥7 axes, all cyclic angular gaps strictly acute, and genuinely unequal reciprocal feature magnitudes. This is a full exclusion of the equal-magnitude subclass, not a general rank-two closure, locked row, higher-rank case or unrestricted RT solution.

## Exact replay and nonvacuous isolated contact

BigInt rational replay checks 4,200 full determinant sum identities, 4,200 substituted factorizations, 44,100 strict monotonic polynomial differences/slope bounds, 9,801 finite regular-grid offset panels and 2,636,502 explicit inverse translation maximum-label checks, 4,788 exact monotonic gain-ratio sign controls. All rational signs are decided by integer cross products. These are independent controls, not the universal proof by sampling; Sections 2–4 are analytic.

An isolated four-ray true-gain balanced contact in the equal-radius setting exists exactly, so the local reflection and parity constraints are nonvacuous. Take t=1/3, δ=2/3, U=V=5/3. Normalized unit direction coordinates (x,√5 y)/27 in gauge order a,x,y,b are (27,0), (−18,9), (−3,−12), (22,7), with actual vectors scaled by √δ. Each has exact squared norm δ. Their positive balance uses z=(3,7,7,3). All six C=t h_j/h_i with h=(1,5/3,25/9,125/27), zero determinants E=O=0, and all 64 pair floors of the eight signed reciprocal rays pass exact rational dot checks. This is a genuine admissible individual geometric true-contact pattern, not a complete actual recovery row: the global maximal-price argument rules out simultaneous required co-contacts. It explicitly demonstrates the proof does not erroneously exclude every local equal-radius four-ray atom.
