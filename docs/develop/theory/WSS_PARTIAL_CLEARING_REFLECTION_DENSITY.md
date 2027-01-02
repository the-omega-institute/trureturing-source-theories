# Reflection null combinations across partially cleared Fibonacci matrices raise non-WSS density above 19.37%

## Statement and prior scope

Using the actual Fibonacci determinant kernels, their protected denominator clearing, and the prior reflected odd-pole profiles, we obtain
 λ=liminf_{X→∞} #{p≤X non-WSS}/π(X)
 ≥10427254840868758839100897466772509/53809739077104192231568182359986290
 >1937/10000=19.37%.
 Moreover for EACH split/inert class separately the non-WSS relative lower density is at least 47782193/1365000000 >7/200=3.5%.

New contribution: the second-order reflection proof extends into primes for which the rows are only partially cleared. Instead of requiring each reflected nullvector to annihilate all contacts, eliminate their extra unscaled-row contact matrix over F_p, using a large subspace of linear combinations. Mutual p² pairings remain exact; yields new disjoint positive determinant contribution 13/540. Same actual reflected-odd-pole rank theorem, same retuned five rational scales, no parameter retune. No WSS existence/nonexistence, universal Wall lifting, or new public-open KPI.

Library-first: actual protected WSS_DOUBLE_REFLECTION_DENSITY.md (#2141), WSS_LITERAL_POLE_SCHUR_DENSITY.md (#2155), WSS_REFLECTED_ODD_POLE_SCHUR_DENSITY.md (latest global >18.95% with reflected odd/double-pole Schur and retuned five scales), WSS_SPLIT_INERT_SEPARATE_NON_WSS_DENSITY.md (#2179) and WSS_COMPLEMENTARY_PARITY_DETERMINANT_DENSITY.md (#2082). Source-theories index commit 152eb93b4510515e04c09cb9562232c2bebc6cd8. Primary Sun/Williams WSS harmonic identities, Nishibuchi arXiv:2612.24870v2, Ogarko arXiv:2612.36233v2 (base2 common reflected nullvector p² lower, scale and pole methods) credited. Here no claim of invention of generic nullspace argument: new structural application to nonuniform clearing actual WSS matrix and new prime range. Bounded public search for WSS partial-clearing reflection null combination found original preprint, prior base2 works, not this rank extension. No RH premise.

## 1. Literal matrix and partially cleared range

Use legal L multiples of3, I={odd 1≤x≤4L/3} ∪ {even 2≤x≤2L/3}, and for either original or companion
 S_{d,c,opp}(x,j)=Σ_{k∈Z,|dk−c|<dx,k≡x+opp mod2}(d/|dk−c|)^j,
 D(x,j)=S_{3,1,0}(x,j)−S_{5,c,opp}(x,j), (c,opp)=(1,0) or (2,1).
 Actual K_xy=2x(D(x,1)−D(y,1))/(y²−x²) offdiag, K_xx=D(x,2). Let A=diag(L_x)Kdiag(L_x) be the protected nonsingular cleared integer matrix. For p²>10L its actual clearing exponent w_x(p)=v_p(L_x)∈{0,1}, with w_x=1 if a literal denominator p-pole exists or the outer collision threshold holds: odd x, p≤max(x+2L/3,x/2+2L/3); even x, p≤x+4L/3. This exact rule is unchanged.

Restrict new contribution to 2L/3<p≤L, p sufficiently large, so p²>10L. Put r=2L/(3p)∈[2/3,1). All even rows cleared by outer threshold. Let U_0={odd x∈I:w_x=0}, only unscaled indices. Necessarily x<p−2L/3 by outer threshold, hence all are p-units and |U_0|≤(p−2L/3)/2+O(1) uniformly.

Remove only local p-unit parts of L_x from rows/cols. Normalize each p-unit row x by factor2x (unit); leave every row x divisible by p untouched (important for zero square residue block). This yields integral matrix B over R_p=Z_(p) with determinant valuation same as A. For p-unit rows B_xy=p^{w_x+w_y}K_xy/(2x). On those rows/columns this is symmetric; offsquare contacts with both weights1 vanish modp, including zero-square contacts, because p²K factors have at most one p-pole for distinct squares. Within any p-cleared square block its normalized entries are exactly same as the donor p²K block. No nonunit normalization of zero-square rows.

## 2. Actual even-center blocks at 2/3 < p/L ≤ 1

For each even integer center a with 0<a<p c_*, select the whole square class x_i=|a+ip| in I. Here c_*=1/5 for original split p≡±1 mod5 or companion inert p≡±2; c_*=1/3 for other prime/kernel classes. These are the even safe pole caps from #2141. At this new range the signed offsets are exactly i=−1,0,1:
 x_0=a even≤2L/3, x_{−1}=p−a and x_1=p+a odd≤4L/3 because a/p<c_*≤1/3≤2r−1; x_±2≥2p−a>2L/3, and all higher indices excluded by actual cutoffs. All x_i p-units; supports for different centers disjoint since 0<a<p/2 and distinct square residues. Each selected row weight1: center even automatic, reflected odd x≥p−a satisfies x+2L/3>p. Thus no selected row unscaled; entire selected block falls inside literal p²-cleared region.

For each endpoint d,c,opp, the coefficients of actual pole part in D are sums over eligible integer positive multipliers ℓ with ℓp<d x_i and
 ℓp≡±[d(x_i+opp)−c] mod2d,
 of signed (d/ℓ)^j. Denote total signed sum by ρ_j(x_i). At p²>10L no higher p-power pole occurs. For center even a, there are no poles: d3,c1 threshold a<p/3; d5 minimum pole threshold p/5 for cap1/5 and 3p/5 for cap1/3. For x_±1=p±a parity odd, eligible literal denominators even, so ℓ even and ℓ=d odd excluded. For d3, 3a/p<1, so no eligible ℓ between d(p−a)/p and d(p+a)/p. For d5 cap1/5, same since 5a/p<1. For cap1/3, 5a/p<5/3, only possible even ℓ=4,6 near d5; both forbidden by residue: original inert p mod5±2, odd state denominator condition ℓp≡±1 mod5 excludes 4,6; companion split p mod5±1, odd state condition ℓp≡±2 excludes 4,6. Hence no pole crossings. In particular u_i=ρ_1(x_i), w_i=ρ_2(x_i) are independent of chosen center and satisfy u_0=w_0=0, u_{−1}=u_1, w_{−1}=w_1 exactly. All actual signs from positive absolute denominators, D difference as stated.

Let h_i=D(x_i,1)−u_i/p integral at p. Then h_{−1}≡h_1 modp: boundary ranges differ over symmetric interval dp−da<e<dp+da in positive integer denominators; exclude all p multiples and reflect e→2dp−e. The residue condition ±[d(x_i+opp)−c] mod2d is preserved, k parity on ± nodes same, endpoints cannot occur since not divisible by d in residue; reciprocals cancel modp and fixed point multiple p excluded. This is the same literal regular-reflection identity as #2141, now for offsets −1,0,1 and new allowed widths. No claim for parity-mismatched or incomplete blocks.

## 3. Individual reflected nulls and mutual p² forms

On every selected block normalize both rows and columns by λ_i=1+ip/(2a), units; elsewhere leave B unchanged. Call total matrix B'. This is an invertible diagonal local operation. Within a selected block multiply by2a; the exact congruence modulo p² is H+pG, with
 H_ij=(u_i−u_j)/(j−i), G_ij=(h_i−h_j)/(j−i) for i≠j,
 H_ii=sgn(a+ip) w_i, G_ii=0.
Because x_j²−x_i²=p(j−i)(2a+(i+j)p), the two λ factors cancel the linear correction 2a/(2a+(i+j)p) modulo p²; diagonal uses λ_i²/(1+ip/a)≡1 modp². Unit denominators because p odd large, i,j∈{−1,0,1}. H common over selected centers, reversal anti-conjugate exactly; G reversal anti modp, diagonal zero. The even reversal subspace dimension2, odd dimension1, so choose common primitive integral reversal-even z with H z=0. Explicit possible z=(u,w,u), where u=u_1,w=w_1, cleared denominators and primitive divided by gcd; if u=w=0 take center coordinate vector. (Check H block [[−w,u,0],[u,0,−u],[0,−u,w]].) Primitive gives unit coordinate mod every p.

For any such individual z_a copy supported on its square block:
* It annihilates all CLEARED rows and columns modp: within block H z=0, all other square classes' entries with both weights1 vanish modp. Every selected block is full square class, so no missing contacts here. Includes p-divisible zero-square rows that were not symmetrically normalized.
* It has self-pairing zero modp² by reversal-even z and B'_a anti-reversal modp² (2 unit).
* Any two selected centers a,b of SAME even parity have exact normalized interblock entries
 B'_{x_i(a),x_j(b)} ≡ p(u_i−u_j)/(b²−a²) (mod p²)
 since all selected weights1, p-unit rows, λ≡1 modp, regular parts vanish at this precision. Common array u and common z give skew-symmetric coefficient in i,j, hence mutual pairing z_a^t B' z_b≡0 modp². Applies to all selected centers incl any primes where z primitive coordinates vary.

Unlike the earlier fully cleared proof, individual z_a may have nonzero modp contacts with unscaled U_0. We do NOT claim those vanish or reuse p²K globally.

## 4. Kill the unscaled contacts by finite-dimensional null combinations

Let N_c be number selected even centers. Since their supports disjoint and each z_a primitive, their reductions in F_p^L are independent. The space of their combinations has rank N_c over F_p. Consider the contact linear map
 Ψ:F_p^{N_c}→F_p^{U_0}, (c_a)↦(Σ_a c_a z_a^t B' e_b)_{b∈U_0}.
 Its kernel has dimension d≥max(0,N_c−|U_0|). All unscaled indices and selected ones are p-units, so B' symmetric on these contacts; the same d constraints simultaneously kill left and right. Lift any basis of ker Ψ to integer/local coefficient representatives, obtaining vectors v_1,...,v_d as actual combinations of z_a, with independent reductions and thus extendible to a basis of R_p^L (take unit pivot minor and add ordinary basis vectors). Every v_i annihilates all rows and columns modp: scaled contacts by §3, unscaled by construction. All mutual pairings v_i^t B' v_j lie in p²R_p because the entire z_a pair matrix did, regardless of lifts. Under corresponding unit change of basis Q^t B' Q, its first d rows and cols divisible by p and their common block divisible by p². Factor p from each of first d rows then from each of first d columns; the remaining matrix is integral. Therefore
 v_p(det A)≥2d≥2 max(0,N_c−|U_0|).
 Genuine second-order determinant gain even though some original weights zero. It is not an unsupported combination of individual null estimates or a claim of p² matrix-wide normalization.

Since N_c=p c_*/2+O(1), |U_0|≤(p−2L/3)/2+O(1), this yields
 v_p(det A) ≥ L max(0,2/3−(1−c_*)x)−O(1), x=p/L, for 2/3<x≤1.
 The bound holds individually for each kernel; cap c_* assigned as above by split/inert, exchanged. This is unconditional, no WSS assumption.

## 5. Disjoint PNT budget and exact density arithmetic

Old second-order reflection contribution covered p/L∈[2/123,2/3]; our new open-left interval disjoint. Prior reflected odd-pole full rank profiles vanish for all x≤1 (actual proof 2j+z≤x), so no overlap with either their baseline b or W-only q. Fixed prime2 disjoint for large L. The limsup determinant upper G=89/27 unchanged; exact weighted prime sums converge by PNT separately in split/inert classes. Thus each actual determinant receives additional leading unconditional lower contribution
 C_new=(1/2)∫_{2/3}^1 [max(0,2/3−4x/5)+max(0,2/3−2x/3)] dx
 = (1/2)(1/90+1/27)=13/540,
 with O(1) rounding per prime summing o(L²). Each individual determinant gets same leading bound by exchanged PNT assignments. Averaging preserves it as well; no statement that the two individual matrices are independent.

Use exact previously accepted retuned five-scale parameters s_j=(21/128)^j,j=0,...,4, weights s_j/Σs, R=187/16, cap243/500, base L multiples of3·128^4. The prior b,q profiles and test integrals remain identical:
 B=661/1638, H=4861979401447321565026384690618811/1353474472921637572665409536000000,
 F=597288701044557578327985152181/105165071711082950479052800000.
 Earlier fixed2 contribution >77/250 and earlier reflection >69041/10^6. Same PNT/Abel density inequality gives
 λ≥(H+B−G+77/250+69041/10^6+13/540)/F
 =10427254840868758839100897466772509/53809739077104192231568182359986290 >1937/10000.
 For each split/inert class separately keep one matrix assigning shape1 in that class, drop other nonnegative W-only term, use ∫q1/2=8/3, max q1=2/3, legal scales L=3 floor(X/45) as #2179 and reflected odd-pole extension. With extra C_new, class relative lower bound is
 (8/3−G+B+77/250+69041/10^6+13/540)/5 =47782193/1365000000 >7/200.
 All exact arithmetic; no parameter-only gain, no empirical WSS frequency.

Exact replay constructs actual partially cleared full matrices modulo p² (unit normalization only p-unit rows), all weights from literal denominators and outer rule, whole selected square classes, shared pole arrays, H+pG, primitive nulls, cleared contacts, symmetric unscaled contacts, mutual p² forms, actual finite-field contact kernel basis and full-lattice pairings for lifted combinations. Also exact disjoint interval arithmetic and density fractions. Written proof plus exact arithmetic, not native Lean or final WSS solution.
