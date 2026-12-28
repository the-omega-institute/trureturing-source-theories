# RT quantum recovery: mixed-rank reciprocal clipping and exact homogeneous-type compression

> This volume uses the `generic-v1` atomizer. Once published, existing text remains byte-stable. Corrections and additions belong after the final append anchor.

## 1. Position, provenance and status

This independent manuscript extends the RT quantum resource-recovery incidence cone developed in [IncidenceRecoveryCone](https://github.com/the-omega-institute/trureturing/blob/dev/D5/S3/Quantum/Recovery/Projection/IncidenceRecoveryCone.lean) (source blob `f3fdd5832553773cfcb2c706204994a12571ebd5` at inspection), the Dec 26 [weighted binary response](https://github.com/the-omega-institute/trureturing/pull/47431), and the [prior unit-rank and two-group results](https://github.com/the-omega-institute/trureturing/issues/47394). The main repository is the authority on formalization and frozen membership. This volume supplies mathematical prose, not a freezing or settlement record.

Production: on 27 December 2026 the RT research worker developed the proofs and exact arithmetic controls from the pre-existing physical incidence model; separate review workers inspected the two arguments and their exact controls, returning PASS. The coordinating worker integrated the results. The implementation and review seats were separate agents, from the same model family; this is internal mathematical review, not external refereeing. The results are repo-derived; no world-priority claim is made.

The physical interpretations use the previously established written arbitrary-CPTP incidence reduction as a supplier; the scalar results below state their assumptions explicitly and do not require that reduction to be re-proved here. The main-repository candidate `D5/S3/Quantum/Recovery/Projection/MixedRankFanInOptimum` addresses the actual scalar three-label lower bound, attainment, mandatory support and own-only gap, not the entire mixed-rank clipping criterion, arbitrary-type compression, or full quantum channel assembly. Its admission, freezing and coverage must be read from the main-repository ledger, not inferred from this manuscript.

## 2. Literal physical weights and clipped candidate

Let g≥1, positive integer branching n_i, reference k≥1, ranks r_i=min(n_i,k), positive physical source prices λ_i, loss t∈(0,1). Write B_ij effective coefficient (destination i, source j): physical mass is n_i k B_ij for i≠j and n_i r_i B_ii for i=j. These are the incidence model's literal physical weights. Its scalar Schmidt identity is IncidenceRecoveryCone.row_schmidt_elimination, and its finite probability-pair equivalence is IncidenceRecoveryCone.quartic_all_iff_probability. ReferenceRiskGrowth supplies the heterogeneous denominators; BinaryWeightedIncidenceOptimum supplies the two-label response.

Let M=tJ+B, B≥0. The full row gate is ∑ p_i/(Mp)_i≤1 for every probability p. By Cauchy as in the prior unit theorem, this is equivalent to ∑ M_ij q_i p_j≥(∑√(p_iq_i))² for all probability pairs p,q, or equivalently
F(M,z,R)=∑(M_ii−1)z_i²+∑_{i<j}z_i z_j(M_ij R_i/R_j+M_ji R_j/R_i−2)≥0
for z≥0 and R>0, with all boundary pairs by continuity. The local weighted physical objective is ∑_i λ_i n_i r_i B_ii + ∑_{i≠j}λ_j n_i k B_ij, no separate per-column caps. Define w_i=√(λ_i/n_i)>0, d_i=r_i/k∈(0,1]. Independent reciprocal clipped M is C_ii=1 and C_ij=clip(w_i/w_j,[t,1/t]); C_ij C_ji=1. The pairwise AMGM proof guarantees actual full gate for every g. The clip minimizes the pair cross cost if diagonal reserve is fixed at singleton floor, since cross weights n_i k λ_j=k n_i n_j w_j².

**Theorem 2.1 (Sharp mixed-rank clipping criterion).** Sort w; near pairs have $\max(w_i,w_j)/\min(w_i,w_j)\le 1/t$, including equality. A far pair strictly exceeds 1/t. For g=1 the clip is always optimal regardless of d_1. For $g\ge2$, the independently clipped matrix minimizes the weighted physical objective over the full row gate and entry floors **if and only if** one of the following two cases holds:
(A) all pairs near AND every d_i=1; or
(B) every connected component of the near graph is a single equal-effective-price tier; there are at least two such components, every non-singleton tier is saturated (all d_i=1). Define D diagonal by D_aa=d_i for singleton tier a={i}, D_aa=1 for every non-singleton tier. Let H symmetric, H_aa=0, H_ab=min(w_a,w_b)/(t max(w_a,w_b)) for distinct tiers. Then $D-H$ is positive semidefinite, equivalently $\rho(D^{-1/2}HD^{-1/2})\le 1$.
If neither case holds, a strictly lower weighted full-gate allocation exists. If original clip is strictly below every actual source upper cap, the strict improvement exists under those caps as well by taking a sufficiently small step along a strict direction. At t=1 zero allocation is trivial optimum. This theorem includes all threshold equalities, arbitrary positive λ, arbitrary branch ranks. For the same price tiers with saturated ranks D=I, recovering precisely the previous theorem. Mixed ranks are a genuine extra obstruction even where all individual pair tests admit independent clipping.


**Proof.**

Use the exact same elementary closed finite conic supporting argument as the prior unit theorem (restated here to avoid any unproved transfer). At candidate C, active full-gate linear normals q_i p_j form compact set indexed by tight probability pairs; additionally floor coordinate unit normals for C_ij=t. All normals nonnegative and entry sum1, so conic hull closed (cone over compact hull in hyperplane entry sum1). If positive physical cost vector not in it, strict separation gives negative-cost direction V with nonnegative active derivatives. Add sufficiently small positive all-ones to keep negative cost and make each active derivative strictly positive. Compactness of both probability simplices gives neighborhood of active set with derivative positive, remainder has positive minimum slack, thus sufficiently small positive step feasible both full gate and floors. This proves necessity, sufficiency by summing tight inequalities. Accordingly exact local optimality iff finite nonnegative weighted law on tight p,q whose moments N_ij=E q_i p_j satisfy N_ii=λ_i n_i r_i, N_ij≤λ_j n_i k, with equality for all C_ij>t.

Every tight p,q for a clipped reciprocal C has identical support by separate AMGM equality for all pairs (strictly positive C forbids zero vs nonzero unmatched opposite support); on the shared support z_i=√(p_iq_i), R_i=√(q_i/p_i), all C_ij R_i/R_j=1. Non-normalized z,R represent such tight probability atoms after scaling p by P=∑z/R, q by Q=∑z R, and atom mass by PQ, so moments can be taken in z,R coordinates exactly. Put v_i=√k n_i w_i; u_i=z_i/v_i. The diagonal moment constraint becomes E u_i²=d_i. For sorted i<j, the reverse arc (j,i) always has C_ji>t, and its active moment forces:
- near: R_j/R_i=w_i/w_j, N_ji=v_i v_j(w_i/w_j) E u_i u_j = λ_i n_j k E u_i u_j. Thus E u_i u_j=1. By Cauchy and d_i,d_j≤1 this requires d_i=d_j=1; then E(u_i−u_j)²=0, i.e. u_i=u_j atomwise. The opposite equality/inequality automatically holds also at threshold.
- far: R_j/R_i=t, N_ji=v_i v_j t E u_i u_j gives E u_i u_j=H_ij=w_i/(t w_j)>0. Opposite moment automatically ≤ λ_j n_i k strictly. Ratios only apply where support positive; moments vanish otherwise.

Thus each non-singleton near component must be saturated and u values identical atomwise. Since common second moment1, some atom supports the whole component. A far pair within it contradicts the near path ratio R_j/R_i=w_i/w_j versus t. So every near component is complete. Components are disjoint sorted price intervals (every gap between consecutive near groups is strictly far). If ≥2 components, any component containing unequal prices forces contradiction: a far edge to outside component has positive mixed moment, hence some atom supporting that outside vertex and all within the component. Cross-component ratios force identical R within it, conflicting with near unequal ratio. Therefore every component is a constant-price tier. If only one component, all pairs near and ranks saturated: case (A). In (A), one tight nonnormalized atom z_i=v_i, R_i=1/w_i, yields exact N_ij all costs, proving sufficiency.

For ≥2 tiers, let U_a common u on each tier; its diagonal moment d_a (1 if non-singleton) and intertier moment H_ab. Every atom supports at most two distinct tiers, since three ordered tiers require R_b/R_a=t, R_c/R_b=t and R_c/R_a=t simultaneously, impossible t∈(0,1). For support≤2 the signed outer-product matrix with U_a² diagonal and −U_aU_b offdiag is PSD; singleton naturally PSD diagonal. Sum weighted atoms giving exactly D−H PSD. Conversely D>0; put H'=D^(−1/2) H D^(−1/2), irreducible nonnegative symmetric positive offdiag, Perron vector h>0 with H'h=ρh, ρ≤1. For each pair a,b select atom V_a=√(H'_ab h_b/h_a), V_b=√(H'_ab h_a/h_b). Each tier's sum of V² over pair atoms is ρ≤1. Add singleton V_a=√(1−ρ), set U_a=√d_a V_a; moments E U_a²=d_a, E U_aU_b=H_ab. Expand each tier to z_i=v_i U_a, R constant within equal-effective-price tier and R_b/R_a=t on pair support. Every original pair is tight; preceding moment computations certify full physical cost dual. This works at ρ=1. For a real symmetric nonnegative matrix the Perron eigenvalue is spectral radius (absolute quadratic via absolute vectors). Thus D−H PSD iff stated normalized Perron criterion. g=1 directly requires B_11≥s=1−t and clip attains.


## 3. Three-label obstruction

**Proposition 3.1 (Pairwise certification does not imply full optimality).** Take actual n_i=1, reference k=2, ranks r_i=1, t=9/10, λ=(1,9,81) and w=(1,3,9). Write $s=1-t$. All effective-price pairs are far. D=I/2, H_12=H_23=10/27, H_13=10/81. Each 2×2 principal minor of D−H is strictly positive (H_ab<1/2), unit-rank comparison I−H is PSD (all row sums of H<1), but D−H is not PSD: for h=(1,1,1), hᵀ(D−H)h=3/2−2(20/27+10/81)=−37/162<0. Thus every pair's local mixed-rank clipping optimality holds (the actual binary restriction), but the actual full three-way optimizer must strictly improve on independently clipped pairs; prior unit theorem predicts no issue for same weights. Each physical source cap has strict slack in the clipped model: column1 mass s+2k(1/t−t)=17/18<1; columns 2,3 smaller. This is entirely literal finite integer incidence (the prior general incidence realization provides a physical carrier, no abstract arbitrary negative allocation).

For an explicit rational full-gate improving row, v_i=√2 w_i, ε=1/10^10, modify C as follows:
M_ii = 1 + (21/20) ε/(2 w_i²);
for j>i, M_ji = (1/t)(1−ε/(w_i w_j));
for j>i, M_ij = t unchanged.
Every entry remains ≥t, since δ_ij=ε/(w_iw_j)≤ε<1−t². The diagonal physical increment is ≤(21/40)ε and the cross entries only decrease, so each physical source sum stays <1. Weighted change in actual physical cost is
ε[(21/20) Σ d_i − 2Σ H_ab] = ε(63/40−140/81)=−497 ε/3240 <0.
We verify the entire homogeneous gate, not merely pairwise tests. Normalize u_i=z_i/v_i so ∑ u_i²=1 (z=0 trivial). For each i<j, let A=C_ji R_j/R_i; its reciprocal equals C_ij R_i/R_j. The exact clipped residual F0=Σ z_i z_j(A+A^-1−2)≥0. After perturb pair term becomes (1−δ)A+A^-1−2. For 0≤δ≤1/4 we have
(1−δ)A+A^-1−2 ≥ 1/2(A+A^-1−2) − δ − 2δ².
Indeed subtracting half gives (1/2−δ)A+1/(2A)−1≥√(1−2δ)−1≥−δ−2δ². Last inequality by squaring 1−δ−2δ²≥0 and observing its square≤1−2δ (since δ≤1/4). Since z_i z_j δ=2ε u_i u_j and δ≤ε, and Σpairs u_i u_j≤1, we obtain
Fε ≥ F0/2 + ε[(21/20)−2Σpairs u_i u_j]−4ε².
Let δ0=1/160. If min u_i≤δ0, then Σpairs u_i u_j≤1/2+2δ0 (remaining pair product≤1/2, other two≤δ0 each). So Fε≥ε/40−4ε²>0. If all u_i>δ0, the cyclic three coefficients A_21 A_32 A_13=(1/t)(1/t)t=10/9 independently of R. Because (103/100)^3<10/9, one of these positive oriented coefficients exceeds 103/100; its corresponding reciprocal pair residual≥(3/100)²/(103/100)=9/10300. All z_i≥u_i>δ0, hence F0≥9/(160²·10300). Since [21/20−2Σpairs u_i u_j]≥−1, Fε≥9/(2·160²·10300)−ε−4ε²>0. These are exact rational inequalities. Thus the displayed physical matrix satisfies full row gate over every p,q, all three source budgets strict, and strictly reduces the price cost.


## 4. Exact homogeneous-type compression

Take type 1 of m≥1 distinct physical labels with common n_1≥1, r_1=min(n_1,k), price λ_1>0; type 2 of l≥1 distinct labels with n_2≥1, r_2=min(n_2,k), λ_2>0. All labels occur in one actual row and the same reference dimension k≥1. Physical allocation for effective B_ii is n_type r_type B_ii. Effective offdiag B_ji has physical allocation n_destination k B_ji. Full gate ∑ p_i/(t+(Bp)_i)≤1 for all probability p at 0<t<1 equivalently the linear probability-pair cone. Optionally impose per-original-label physical source cap γ_1 on type1, γ_2 on type2; these caps equal within each type but otherwise arbitrary nonnegative. This permits exact residual source-budget problems (even γ_i≤1).

**Theorem 4.1 (Exact two-type compression and feasibility).** In the stated setting the original feasible capped problem is equivalent to the ordinary binary full-gate problem with compressed total diagonal costs $C_1=m^2n_1r_1$, $C_2=l^2n_2r_2$ and off-diagonal source costs $E_1=mln_2k$, $E_2=mln_1k$, and total type source caps $m\gamma_1$, $l\gamma_2$. The weighted objective is preserved or reduced under compression and exactly preserved under expansion.

**Proof.** Average B over both type permutation groups, preserving full gate by linearity of pair inequalities, preserving weighted cost, and preserving equal within-type column caps. The symmetric result has within-type diagonal a_h and constant offdiag b_h≥0 (if size1 use b_h=0), and cross type constants e=B_{1,2}, c=B_{2,1}. Redirect all within-type cross amounts to own: in a type of size m, set new effective diagonal D_1=a_1+(m−1)b_1 and new within-type crosses0. This choice preserves the sum of effective within-type entries (does not transfer physical budget verbatim where r<k), decreases physical source cost by n_1(k−r_1)(m−1)b_1 per column, never increases cap. Same for type2 D_2=a_2+(l−1)b_2. Every original feasible symmetric row passes the test on probabilities uniform within each type; these denominators are unchanged by redirection. Conversely for the redirected row, fix type total probabilities P and 1−P. Type1 resolvent terms p_i/[t+e(1−P)+D_1 p_i] are concave in p_i (second derivative −2D_1 K/(K+D_1 p_i)^3≤0, K=t+e(1−P)>0). At fixed P their sum is maximized at uniform p_i=P/m. Same type2. Thus redirected actual full gate holds iff the compressed ordinary two-label gate holds for Bbar=[[D_1/m,e],[c,D_2/l]]. This proof covers singleton types, vanishing D, t>0 and every normalized p; full gate not just aligned or binary faces. Conversely any feasible Bbar expands to feasible original with within-type own only, exact same compressed physical cost and cap. So compression exact, not a lower bound.

Put effective compressed own costs C_1=m² n_1 r_1, C_2=l² n_2 r_2, offdiag source1→2 cost E_1=m l n_2 k, source2→1 cost E_2=m l n_1 k. These are actual TOTAL type physical payments. Per original column, type1 consumes [C_1 Bbar_11 + E_1 c]/m, type2 [C_2 Bbar_22+ E_2 e]/l. Hence exact capped feasibility iff compressed binary cone with source bounds A_1=m γ_1, A_2=l γ_2 and conversion U=E_1/C_1=(l n_2 k)/(m n_1 r_1), V=E_2/C_2=(m n_1 k)/(l n_2 r_2), UV=k²/(r_1r_2)≥1. Can fill spare shared source caps on own, monotone full gate. Apply prior exact mixed binary response: write s=1−t, X=A_1/C_1−s,Y=A_2/C_2−s. Reject if X<0 or Y<0; otherwise max score is sqrt((t/U+Y)(X+Ut)) for X>U²Y (c>0, e=0), sqrt((t/V+X)(Y+Vt)) for Y>V²X (e>0,c=0), and t+√(XY) otherwise. Feasible iff max score≥1. Explicit c*=t(X−U²Y)/(U(t+UY)) in first branch, e analogously; actual expanded row achieves this exact criterion. Thus the entire capped set is solved for two homogeneous types, irrespective of total number of distinct labels. Saturated within-type rank r=k allows cost-neutral within-type redirection; if r<k and a positive within-type cross is present in symmetrized allocation, strict physical cost decreases.


## 5. Exact weighted objective without independent caps

**Theorem 5.1 (Exact two-type weighted support response).** Under the hypotheses of Theorem 4.1, without independent caps, the weighted optimum is given by the explicit selected minimizer and cost below. Define A=λ_1 C_1, B=λ_2 C_2, E=λ_2 E_2 (price on source2), F=λ_1 E_1. These strictly positive coefficients satisfy EF/(AB)=k²/(r_1 r_2)≥1. For compressed shifted Mbar=tJ+Bbar, let X=Mbar_11−1, Y=Mbar_22−1, u=Mbar_12=t+e, v=Mbar_21=t+c. Exact binary gate iff X,Y≥0, u,v≥t and √(XY)+√(uv)≥1. Actual price cost
K=(A+B)s−t(E+F)+AX+BY+Eu+Fv.
Set h=√(uv)≥t. For fixed h, least own cost is 2√(AB) max(1−h,0), attained at X=(1−h)_+√(B/A),Y=(1−h)_+√(A/B), unique if h≤1 by AMGM and positivity (if h≥1 X=Y=0). Least cross cost C(h) from exact elementary pair minimization is
u(h)=clip(h√(F/E),[t,h²/t]), v(h)=h²/u(h).
Let H=t max(√(E/F),√(F/E)). Then
C(h)=max(E,F)t+min(E,F)h²/t for t≤h≤H,
and C(h)=2√(EF)h for h≥H.
These agree at H with equal derivative. C increasing. Since t<1, h>1 never optimal (own cost0 and cross increasing). On [t,1], minimized function is C(h)+2√(AB)(1−h). Its derivative in clipped part is 2 min(E,F) h/t−2√(AB); derivative in free part is 2√(EF)−2√(AB)≥0. Therefore a selected exact minimizer is
$
\begin{aligned}
h_*&=\operatorname{clip}\left(\frac{t\sqrt{AB}}{\min(E,F)},[t,1]\right),\\
K_*&=(A+B)s-t(E+F)+C(h_*)+2\sqrt{AB}(1-h_*).
\end{aligned}
$
This is explicit radicals/arithmetic, no numerical optimization. If EF>AB (at least one rank unsaturated), function strictly increasing on free part and strictly convex on clipped part; unique h* and unique compressed X,Y,u,v. If EF=AB (both saturated), the unconstrained clipped critical point is H; if H≤1 the entire interval [H,1] is optimal, if H>1 unique h=1. The displayed selection remains a minimizer, not a claim of uniqueness on the flat interval. For the selected minimizer, h*=t means its compressed cross vanishes, and h*=1 means its own reserves vanish; when t<h*<1, EF>AB, one cross zero (expensive shifted variable at floor) and other positive, and both own reserves positive. If the expanded minimizer satisfies caps it attains the capped optimum too; otherwise capped feasibility still exactly §1 but this unconstrained cost formula is only lower bound. This gives any number of labels of two actual homogeneous types, including unequal physical multiplicities, prices and mixed ranks. In the saturated unit equal-price two-group case h*=min(1,H), h=1 always also optimal, recovering the preceding clip formula.


## 6. Actual mixed-rank fan-in optimum

**Theorem 6.1 (Exact scalar global incidence optimum with mandatory fan-in).** For the incidence family described here, the minimum loss is $t_*=(39+\sqrt{905})/77$, and every optimal effective allocation has exactly the two directed shared cross routes from the A labels to B, with equal positive coefficients and no reverse or internal cross. Take three distinct labels A1,A2,B, k=2. One shared row has branching (1,1,2), r=(1,1,2). In addition each A label has one private unit singleton row (n=1,r=1), B has five private unit singleton rows. Every source has total physical allocation one. This integer incidence has actual finite monomial-group realization by the previously independently reviewed integer-incidence realization theorem; therefore full-CPTP compatibility is exactly the physical row gate system, not a special class of decoders. (This is one concrete actual nonbinary family, not mixed branching across arbitrary other rows.) A private singleton requires mass at least s=1−t, so largest available shared per-source caps γ_A=1−s=t and γ_B=1−5s=5t−4; use those caps, assign minimum to private rows. The shared row has two homogeneous types A (m=2,n_1=1,r_1=1), B (l=1,n_2=2,r_2=2), compressed C_1=C_2=4,E_1=8,E_2=4,U=2,V=1. Bounds A_1=2t,A_2=5t−4. Reserves
X=3t/2−1, Y=9t/4−2.
Singleton forces t≥8/9 (Y≥0), and in this range X>U²Y=4Y as long as t<14/15 (compute X−4Y=7−(15/2)t), so at the optimum candidate <0.9<14/15 the exact c-only positive branch applies. Within [8/9,0.9] feasibility iff
 (t/2+Y)(X+2t) = [(11t−8)(7t−2)]/8 ≥1,
 equivalently 77t²−78t+8≥0.
This polynomial strictly increases on [8/9,0.9] (finite difference (t2−t1)(77(t1+t2)−78)>0), negative at 8/9 and positive at 9/10. Therefore exact unrestricted loss
 $
t_* = \frac{39+\sqrt{905}}{77}\in\left(\frac89,\frac9{10}\right).
$
All t<8/9 impossible by singleton; all t in [8/9,t*) fail shared row; explicit expansion at t* with c*=t*(X−4Y)/(2(t+2Y))>0, e=0, compressed residuals X−2c*>0,Y>0 attains full gate by preceding exact binary formula. This constructs compatible actual unrestricted decoder by previous integer incidence theorem. The best own-only route needs t≥(13+√17)/19>9/10: its compressed score t+√(XY)≥1 equivalent to 19t²−26t+8≥0, polynomial increasing in [8/9,1], negative at 0.9 and positive at1. No pure own solution can attain t*; strict exact loss improvement is genuine nonbinary beyond earlier binary graph family.

Moreover all optimum effective routes (not necessarily their CPTP implementations) have both A labels sending positive cross to B, no B→A and no A1↔A2 internal crosses. Proof: at t* full shared cap max score exactly1, strict high branch and Y>0. Lowering either type's total mass even slightly strictly lowers score within high branch by product formula with positive factors; by monotonicity, any larger cap slack also impossible. Sym averaging preserves caps; any within-A cross positive would reduce actual type-A paid mass strictly by redirection (r_1<k), contradicting feasibility at lower type mass. No within-B cross (singleton). Thus all original effective within-A cross entries zero. Every optimum uses the whole shared cap per original column because otherwise actual averaged total <max and infeasible. By strict UV>1 binary two-way reduction and unique one-direction score optimizer, compressed reverse e=0, so every original B→A coefficient zero (nonnegative average). The forward coefficient c>0 is uniquely prescribed in averaged row.

Write original A own a_i and A→B cross c_i; each source cap n_1r_1 a_i+n_2k c_i=a_i+4 c_i=t*. B own d=(5t*−4)/4, no other crosses. The compressed gate at optimum has a positive interior tight probability P∈(0,1) on type A and 1−P on type B: the binary cone has both diagonal reserves strictly positive and score1, hence complete-square residual equality at strictly positive p (also by homogeneous tight z/r choice). For P split uniformly between A1,A2, the original B denominator agrees with compressed. The two original A reciprocal contributions, with positive equal numerators P/2, have sum ≥ compressed contribution by strict convexity of x↦1/x on positive denominators; strict if a_1≠a_2. Compressed gate at P is exactly1, so original feasibility forces a_1=a_2. The two exact source caps hence c_1=c_2=c*>0, because their average is c*. Therefore all optimal effective routes in this actual nonbinary family have exactly the positive A1→B and A2→B shared crosses, no other shared offdiagonal. Private amounts fixed at minimum s per row, as all remaining shared budgets exhausted. This gives an explicit three-label mixed-rank exact global incidence family with mandatory fan-in, not a general theorem excluding cycles for nonbinary rows.


## 7. More homogeneous types and limits

**Corollary 7.1 (Exact compression for an arbitrary finite type partition).** arbitrary finite number of homogeneous types, each common branch n_a, rank r_a, price/cap λ_a/γ_a, type size m_a. Permutation average and redirect within-type cross effective total to own simultaneously; test uniform group probabilities, each group's resolvent sum is separately concave for fixed group totals; hence exact compression to one effective row per type. Compressed total own cost m_a² n_a r_a and cross source b→a cost m_a m_b n_a k. This removes all original within-type multiplicity dependence from gate dimensions (costs retain it), with cap preservation as above. It does not solve compressed nonbinary optimizer if number of types>2. Global hypergraph reduction follows only when corresponding whole incidence automorphism groups and source budgets permit simultaneous averaging, not arbitrary row-wise independent groups.

The general compressed problem with more than two types, arbitrary heterogeneous caps within a type, and unrestricted quantum RT remain open. The proof establishes the feasibility and optimality results for its precise hypotheses only. In particular, the mandatory fan-in statement concerns effective allocations, not uniqueness of CPTP implementations.

## 8. Exact finite controls and literature status

The author performed rational-integer checks on 9,196 far-separated mixed-rank panels, including 1,867 positive-semidefinite cases (8 singular), 2,532 pairwise-positive-semidefinite but globally failing cases, and 3,443 cases where the unit comparison succeeds but the mixed comparison fails. A total of 23,997 assertions were checked. The independently reviewed exact homogeneous-type controls covered 15,552 physical two-type panels and 248,848 assertions, including 2,970 flat minimizer intervals, exact weighted-cost and compression/refund checks, and a rational bracket for the physical fan-in threshold. These finite controls corroborate but do not prove the universal results. The analytic proof above is the primary evidence. The statements are repo-derived rather than asserted as literature-attested or world-first.

## 追加锚（本行以下为增补区）

## 9. Constructive one-cross escape from the canonical Perron route

This append extends the preceding manuscript's exact mixed-rank local results to a many-row, many-label global construction. It builds on [PerronReferenceSaturation](https://github.com/the-omega-institute/trureturing/blob/dev/D5/S3/Quantum/Recovery/Projection/PerronReferenceSaturation.lean) (inspected blob `c77a91507bae8de2188eba71cea27f03b7b23ba9`), which already formalizes the positive Perron own-route and actual dual crossing certificate. The qualitative necessity of the crossing condition is previously established written mathematics, not a result newly claimed here. [ReferenceExceptionPattern](https://github.com/the-omega-institute/trureturing/blob/dev/D5/S3/Quantum/Recovery/Projection/ReferenceExceptionPattern.lean) (blob `a9fa5aa58836c3ac0f20cfb1ecba97d9180b1277`) separately treats two-label exceptional-reference patterns. The new result is a constructive, quantitative one-cross improvement for arbitrary connected physical incidence whenever a crossing comparison fails. It supplies actual source-conserving effective coefficients and a uniform lower bound on the full row-probability-pair gate, rather than relying on an existential minimax argument.

**Theorem 9.1 (Quantitative constructive Perron escape).** Take arbitrary connected finite nonempty physical incidence with positive active branch n_hi and ranks r_hi=min(n_hi,k), N_hi=sqrt(n_hi r_hi). Assume a positive Perron source vector x satisfying N^T N x=rho x, rho>1, and set s0=1/rho, t0=1-s0, S_h=sum_i N_hi x_i>0, W=sum_h S_h². The canonical physical own mass is m_hi=N_hi S_h/(rho x_i), effective diagonal a_hi=m_hi/N_hi², with row active probability P_hi=N_hi x_i/S_h. Source budgets exactly one by protected PerronReferenceSaturation. Suppose a failed ordered crossing at row h0 from source j to destination i:
$
G=\frac{N_{h_0i}N_{h_0j}x_ix_j}{kn_{h_0i}}-x_j^2>0.
$

There is an explicit real physical direction and epsilon>0 whose perturbed allocation has every source budget exactly one, nonnegative physical entries, all supported row probability-pair gates satisfied at loss t=t0-epsilon*G/(2W). In fact the gate slack is strictly positive in every row, uniformly bounded below as given below. The direction uses just one cross edge and own-route redistributions over a finite row tree; all other cross entries remain zero. Thus any failed Perron comparison has a realizable one-cross improvement, regardless of the number of shared rows/types; it is not necessary to coordinate a cycle of new offdiagonal entries to beat the own-only threshold.

**Proof.**

First shift one unit of physical route mass from source j's own at h0 to the indicated destination i at that same row. Direction entries need not themselves be nonnegative; the base own masses are positive, and a small multiplier will preserve positivity. This conserves each source total. The derivative of the effective probability-pair gate (at fixed t0) at P_h0,P_h0 equals G/S_h0² at h0 and zero elsewhere, since the own coefficient's derivative per physical unit is P_hj²/N_hj²=x_j²/S_h², while the cross coefficient is P_hi P_hj/(k n_hi).

The row adjacency graph joins distinct rows that share at least one source. It is connected (by the bipartite incidence assumption); choose any spanning tree rooted at h0. For each tree edge parent a, child b choose a shared source l(a,b). Transfer physical own mass in the direction from (a,l) to (b,l), of amount
$
T_{ab}=\frac{G}{Wx_l^2}\sum_{h\in\mathrm{subtree}(b)} S_h^2.
$
This conserves that same source's total, and changes weighted derivatives S_a² d_a and S_b² d_b by precisely -x_l² T_ab and +x_l² T_ab, respectively. Summing tree flows telescopes: root initial gain G distributes at each row h the amount G S_h²/W; at every non-root, incoming weighted transfer minus outgoing equals this amount, and at the root the initial G minus outgoing does too. Thus every gate gains the SAME derivative G/W at its tight probability pair. Only the original selected crossing is introduced, and all remaining movements are within own routes at existing incidences.

Convert all direction physical entries to effective coefficient changes Delta B_h using the exact own/cross denominators; write M_h=max_{i,j}|Delta B_hij|, finite. Let beta=G/(2W)>0. Decrease loss by epsilon beta, and apply epsilon times the physical direction. At each row the probability-pair derivative D_h(p,q)=-beta+sum Delta B_hij q_i p_j has D_h(P_h,P_h)=beta.

For completeness, exact uniform gate bound at each row: Z=sum sqrt(p_i q_i), z_i=sqrt(p_iq_i), baseline residual
F_h=t0(1-Z²)+sum_i a_hi(z_i-ZP_hi)²,
using a_hi P_hi=s0 and sum P_hi=1. Put g_h=number of active row labels and a_min,h=min active a_hi>0. By Cauchy:
||p-z||_1<=sqrt(2(1-Z))<=sqrt(2/t0)*sqrt(F_h),
||z-ZP_h||_1<=sqrt(g_h/a_min,h)*sqrt(F_h),
||ZP_h-P_h||_1=1-Z<=sqrt(1/t0)*sqrt(F_h).
Hence ||p-P_h||_1 and ||q-P_h||_1 are at most C_h sqrt(F_h), where C_h=sqrt(2/t0)+sqrt(g_h/a_min,h)+sqrt(1/t0).
Bilinear difference is bounded by M_h times the sum of these two L1 distances (each probability sums one), so
D_h(p,q)>=beta-2 M_h C_h sqrt(F_h).
Completing the square proves perturbed gate residual
$
F_h+\varepsilon D_h\ge\varepsilon\beta-\varepsilon^2 M_h^2C_h^2.
$
for all probability pairs, including all boundaries.

Choose explicit epsilon>0, e.g.
epsilon = min( t0/(2 beta), min_{h,i with Delta B_hii<0} a_hi/(2 |Delta B_hii|), min_{h:M_h>0} beta/(2 M_h² C_h²), 1),
with empty minima omitted. Then t>=t0/2>0, all old diagonals stay positive, new cross entry positive, all other crosses zero; every physical source total remains exactly one. Every gate slack is at least epsilon beta/2>0, since the bound also holds at M_h=0. The original row gates are exactly equivalent to these probability-pair gates by the protected scalar incidence cone. This completes the explicit construction, which does not require solving any optimizer or knowing the unrestricted rank of the dual.


## 10. Explicit three-distinct-branch physical improvement

**Proposition 10.1 (Literal three-type witness with uniform positive gate margin).** Take k=2, shared row branching (1,2,3) with ranks (1,2,2), plus respectively (2,2,0) private unit singleton rows. The weighted incidence K is diag(2,2,0)+N^T N, N=(1,2,sqrt6). Positive eigenvector x=(1/10,1/5,sqrt6/12) satisfies N x=1 and Kx=12x; hence rho=12. Own-only loss 11/12, unique shared diagonal (5/6,5/24,1/6), private masses 1/12. At shared row p*=(1/10,2/5,1/2). Condition (G) fails on destination2 source3: k n_2 x_3²=1/6 < N_2 N_3 x_2 x_3=1/5. Three branching numbers distinct, so this is not two-homogeneous-type compression.

Set epsilon=1/10000000, t=11/12-epsilon. Private masses 1/12+epsilon. Shared effective coefficients:
B11=5/6-2epsilon; B22=5/24-epsilon/2; B33=1/6-40epsilon; B23=60epsilon; all other crosses zero.
All nonnegative; physical source budgets exactly 1 since shared diag physical factors (1,4,6), B23 cost 4 per unit, and precisely two private rows on sources1,2. Singleton gates exact. For shared pair p,q set Z=sum sqrt(p_i q_i), z_i=sqrt(p_i q_i), F0=11/12+sum_i a_i p_i q_i-Z², a=(5/6,5/24,1/6). Exact expansion
F0=(11/12)(1-Z²)+sum_i a_i (z_i-Z p_i*)² >=0.
The perturbation is F_epsilon=F0+epsilon D(p,q),
D=-1-2 q1 p1-(1/2)q2 p2-40 q3 p3+60 q2 p3.
At p=q=p*, D=9/10.

Uniform gap estimate: Cauchy gives ||p-z||_1 <= sqrt(2(1-Z)) <= sqrt(2/(11/12)) sqrt(F0). Also ||z-Zp*||_1<=sqrt(18) sqrt(F0), since min a=1/6. Finally ||Zp*-p*||_1=1-Z<=sqrt(1-Z²)<=sqrt(12/11) sqrt(F0). Sum constants sqrt(24/11)+sqrt18+sqrt(12/11)<7 via bounds 3/2+17/4+5/4=7, each strict. Therefore both ||p-p*||_1,||q-p*||_1 <=7 sqrt(F0). Every coefficient in D's bilinear part has magnitude<=60, so |D(p,q)-D(p*,p*)|<=60(||p-p*||_1+||q-p*||_1)<=840 sqrt(F0). Thus
$
F_\varepsilon\ge F_0+\varepsilon\left(\frac9{10}-840\sqrt{F_0}\right)\ge\frac9{10}\varepsilon-176400\varepsilon^2>0.
$
The final step completes the square. This is a strict full-gate improvement over the exact own-only minimum, with exact rational physical resource budgets, for all p,q. The witness neither asserts the exact unrestricted optimum nor general multi-type optimizer. Its importance is that an arbitrary incidence spectral criterion predicts failure arising from globally enforced prices, and the explicit physical example passes every probability-pair test.


## 11. Provenance, finite controls and scope of this append

The new arguments were developed on 27 December 2026 by a research agent building on the protected suppliers above, and independently inspected by another mathematical-review agent of the same model family. The reviewer returned PASS on the complete tree redistribution, gate and budget derivations, exact epsilon bound, and three-type rational witness. The coordinating agent separately integrated the result. These internal reviews are not external refereeing.

The arbitrary-tree replay exercised 80 connected three/four-label incidence examples with 8,514 actual shared and private rows, 8,434 tree edges, 9,006 physical conservation/positivity checks and 8,514 positive gate-bound checks, totaling 35,738 exact rational assertions. The independently checked witness replay passed 116,566 assertions, with exact witness gate margin $22059/250000000000$. The broader replay includes controls for the earlier spectral criterion (8,325 panels) but these are not counted as new research. Finite checks corroborate rather than replace the universal proof above. The new statements are repo-derived; no priority or external-literature claim is made.

Theorem 9.1 converts a previously qualitative failed-Perron-edge result into a finite guaranteed loss reduction. It does not calculate the unrestricted optimum, and the quantitative lower bound need not be sharp. The original arbitrary-CPTP realization is a separately established written supplier, not new kernel-native assembly in this append. The case $\rho=1$ has zero baseline loss and cannot improve; disconnected worst components can be handled independently where their comparisons fail. No unrestricted RT solution or new formalization status is asserted. The main repository's frozen declaration ledger remains authoritative.

## 追加锚（本行以下为增补区）

## 12. Heterogeneous rank-weighted compression sandwich

The preceding homogeneous-type compression assumed equal physical branching and rank inside each type. The new construction below drops that assumption. It uses the actual physical coefficients of [IncidenceRecoveryCone](https://github.com/the-omega-institute/trureturing/blob/dev/D5/S3/Quantum/Recovery/Projection/IncidenceRecoveryCone.lean) and the exact binary cone from [BinaryWeightedIncidenceOptimum](https://github.com/the-omega-institute/trureturing/blob/dev/D5/S3/Quantum/Recovery/Projection/BinaryWeightedIncidenceOptimum.lean). The earlier [mixed-rank three-label native result](https://github.com/the-omega-institute/trureturing/pull/47609) and [three-type Perron escape](https://github.com/the-omega-institute/trureturing/pull/47620) are not repeated as new claims. The former relies on homogeneous senders and the latter gives a strict improvement but not the unrestricted optimum.

**Theorem 12.1 (Rank-weighted compression for arbitrary heterogeneous partitions).** Finite row with positive integer n_i, reference k>=1, r_i=min(n_i,k), c_i=n_i r_i. Effective B_ij>=0 (destination i, source j). Literal physical mass m_ii=c_i B_ii, m_ij=n_i k B_ij i!=j, source budget Σ_i m_ij<=γ_j. Loss 0<t<1. Full gate Σ_i p_i/(t+(Bp)_i)<=1 for every normalized probability p; equivalent to protected probability-pair gate.

Partition physical labels arbitrarily into nonempty groups H. No within-group equality of n_i or r_i assumed. For each h put
C_h=Σ_{i∈h} c_i, y_i=c_i/C_h, R_h=max_{i∈h} r_i, E_h^-=k C_h/R_h, E_h^+=k Σ_{i∈h} n_i.
Weighted group cap γbar_h=Σ_{i∈h} y_i γ_i. Define compressed Bbar_hg=Σ_{i∈h,j∈g} y_i y_j B_ij.
The compressed gate is necessary, and each compressed source group g obeys
C_g Bbar_gg + Σ_{h≠g} E_h^- Bbar_hg <= γbar_g.
Proof: choose p_i=P_h y_i for arbitrary normalized group probabilities P_h. For group h, weighted reciprocal convexity yields
Σ_{i∈h} P_h y_i/(t+(Bp)_i) >= P_h/(t+Σ_g Bbar_hg P_g).
Sum over h, so the compressed full gate is necessary (not just the symmetric p family asserted sufficient).
For source j∈g and destination h=g, Σ_i c_i B_ij <= Σ_i m_ij over i∈g, since c_i<=n_i k for i≠j, and equality at own. Strict loss for any positive internal route whose destination rank is deficient (r_i<k).
For h≠g, E_h^- Σ_i y_i B_ij=(k/R_h)Σ_i c_i B_ij=Σ_i n_i k(r_i/R_h)B_ij <= Σ_i m_ij; equality iff every positive such route lands at max-rank destinations. Multiply by source y_j and sum j to prove bound.

Conversely take any nonnegative compressed matrix satisfying the compressed full gate and
C_g Bbar_gg + Σ_{h≠g} E_h^+ Bbar_hg <= min_{j∈g} γ_j.
Expand B_ii=C_h Bbar_hh/c_i (i∈h), B_ij=0 for distinct i,j in same h, and B_ij=Bbar_hg for i∈h,j∈g,h≠g. Every source in group g then has exact common physical mass equal to the left-hand budget expression with E^+. For arbitrary original p with group totals P_h, put u_i=p_i/y_i. Group denominator is K_h+Bbar_hh u_i, K_h=t+Σ_{g≠h}Bbar_hg P_g>0. The function u/(K_h+Bbar_hh u) concave on u>=0 (negative second derivative or tangent identity, including affine zero diagonal); thus contribution Σ_i y_i u_i/(K_h+Bbar_hh u_i) <= P_h/(K_h+Bbar_hh P_h). Sum proves full original gate. This provides an exact sandwich without symmetrizing or altering unequal physical branching labels.

If each group has a common per-original-label cap γ_g (but arbitrary n_i,r_i), the compression lower caps use γbar_g=γ_g. If every destination group receiving positive cross coefficients in the selected compressed matrix has uniform rank, E_h^-=E_h^+ for those groups; for the remaining groups no incoming mass occurs. Thus every such feasible relaxed compressed solution expands exactly at the lower budget, obtaining original full gate with exact caps. In particular an arbitrary heterogeneous sender group with no incoming cross is completely compressible, not merely a lower-bound relaxation. The condition is on the direction of cross support, not on identical branching types. If all groups have uniform rank, the sandwich is exact for every direction even if n_i differ among saturated ranks. If incoming target is mixed rank, E^- may strictly underestimate E^+; exactness is not claimed.


## 13. Exact directed branch for heterogeneous senders

**Theorem 13.1 (Exact binary-directed branch with a rank-uniform receiving group).** Suppose groups A,B have common caps γ_A,γ_B separately, B has uniform rank (A may contain arbitrarily many different n_i,r_i). Let X=γ_A/C_A-(1-t), Y=γ_B/C_B-(1-t), U=E_B^-/C_A, V=E_A^-/C_B; UV=k²/(R_A R_B)>=1. If X<0 or Y<0, impossible by a singleton test of compressed gate. Assume X,Y>=0. Let compressed c=Bbar_BA, e=Bbar_AB. The binary cone and relaxed source budgets imply
1 <= sqrt((t+c)(t+e))+sqrt((X-Uc)(Y-Ve))
<= sqrt((X+Ut)(Y+t/U+e(1/U-V)))
<= sqrt((X+Ut)(Y+t/U)).
The first inequality uses nonnegative compressed diagonal reserves bounded by X-Uc, Y-Ve, and exact binary cone; the middle uses ordinary two-term Cauchy with vectors [sqrt(U(t+c)),sqrt(X-Uc)] and [sqrt((t+e)/U),sqrt(Y-Ve)]. Last since UV>=1. Thus if X>=U²Y, this necessary bound is attained by e=0 and
c*=t(X-U²Y)/(U(t+UY)), own compressed Bbar_AA=1-t+X-Uc*, Bbar_BB=1-t+Y.
Indeed c*>=0, X-Uc*>=0 (if Y=0 it is zero), and Cauchy equality by direct algebra U²(t+c*)Y=t(X-Uc*). The binary gate holds iff the bound>=1, source budgets saturated. Since all incoming crosses target rank-uniform B, expansion proves exact original feasibility in this entire direction branch, for any heterogeneous A. In strict branch X>U²Y, c*>0. With UV>1 and positive score product, equality forces e=0, and if Y>0 forces the two diagonal reserves and c to attain the displayed values uniquely (Cauchy equality formula). Separate opposite branch when A uniform analogous; no exact general mixed-rank receiving-group claim.


## 14. Exact four-distinct-branch global effective incidence optimizer

**Theorem 14.1 (Exact literal four-branch optimum and mandatory unequal-rank fan-in).** Choose reference k=4, one shared row branching (1,2,3,4), ranks (1,2,3,4), group A first three labels (all strictly rank deficient), group B last (saturated singleton). One private unit singleton row for each A label, five for B. These are literal nonnegative integer incidence data, in the setting of prior written finite-group realization/arbitrary-CPTP reduction. Each original source total 1. A private singleton requires mass at least s=1-t, so shared caps t,t,t,5t−4. The group constants:
C_A=1+4+9=14, C_B=16, E_B^-=16, E_A^-=56/3, U=8/7,V=7/6, UV=4/3>1.
X=(15t−14)/14, Y=(21t−20)/16.
The compressed singleton condition gives t>=20/21. In t∈[20/21,97/100], X>U²Y since X−U²Y=(62−63t)/98>0. Binary-directed branch feasibility exactly
(X+Ut)(Y+t/U)=(31t−14)(35t−20)/224>=1
iff F(t)=1085t²−1110t+56>=0.
F is strictly increasing on [20/21,97/100] since F(t2)-F(t1)=(t2−t1)(1085(t1+t2)−1110)>0. F(969/1000)<0, F(970/1000)>0, with both in this interval. Hence exact unrestricted global effective incidence minimum
$
t_* = \frac{555+\sqrt{247265}}{1085}\in\left(\frac{969}{1000},\frac{970}{1000}\right).
$
Explicit c*>0 as above; compressed own A=1−t*+X−Uc*, own B=1−t*+Y. Expand original A own coefficients (14/n_i²)*compressed own A, all three A→B effective crosses c*, no other crosses. Every original physical source budget exact, all private masses s, and full gate for every p by Section 1. Unlike prior #47609 this has four genuinely distinct branch sizes, with three distinct rank-deficient senders; no physical within-group symmetry can be assumed.

All optimum effective allocations have exactly this configuration. At t*, compressed maximal score=1, UV>1, X,Y>0, so equality in the two inequalities forces e=0, both relaxed source budgets exactly saturated, and c=c*. Since all source weights y_j>0 and caps common within groups, no original column can have slack or inequality loss in the compression mass bounds. Every internal offdiagonal into A loses strictly (all r_i<k), hence all internal A crosses vanish; B singleton. e=0 forces all B→A coefficients vanish by strictly positive aggregation weights and nonnegativity. At tight compressed interior probability P,1−P (exact binary cone equality with positive diagonal reserves), evaluate original p_i=P y_i on A and p_B=1−P. The B term matches compressed, and strict reciprocal convexity of denominators within A forces all those original denominators equal. With no incoming/internal crosses these are t*+P y_i B_ii, hence all original own physical masses c_i B_ii equal (since y_i=c_i/C_A). Exact source caps then force equal outgoing c_i=c*. Thus every actual optimal effective row is the explicit directed fan-in, not just an averaged representative. All private masses fixed to s since shared budgets fully used.

For own-only at t>=20/21, the same weighted Jensen lower and exact own expansion imply feasibility iff t+sqrt(XY)>=1, equivalently 91t²−146t+56>=0. The positive root (73+sqrt(233))/91 is the exact own-only minimum (strictly greater than t*). This follows from strict monotonicity on this interval and positive branch. In particular at t*, the own-only score is strictly below the full optimal score because
(X+Ut)(Y+t/U)−(t+sqrt(XY))²=t*(sqrt(X/U)−sqrt(UY))²>0.
Thus this solves the exact global scalar optimizer and mandatory support in a genuinely heterogeneous four-label family, not merely a strict perturbation.


**Proposition 14.2 (A direct full-gate lower certificate with no compression assumption).** For the same four-branch incidence, set $P_*=(31t_*-14)/14$ and take the unnormalized quartic test vectors

$$
x=(4,8,12,14P_*),\qquad y=(1,2,3,4).
$$

For every allowed effective matrix $B$ with source caps $t,t,t,5t-4$, the physical cost factors dominate $y_i^2$ on every route, with strict inequality on all off-diagonal routes into the three deficient destinations. The source inequalities therefore give

$$
\sum_j x_j^2\sum_i y_i^2 B_{ij}\le 224t+196P_*^2(5t-4).
$$

The full probability-pair gate, equivalently the homogeneous quartic gate, implies

$$
\bigl(56(1+P_*)\bigr)^2\le 30t(224+196P_*^2)+224t+196P_*^2(5t-4).
$$

At $t=t_*$ this is equality: use $31t_*=14(P_*+1)$ and $P_*(35t_*-20)=16$ to expand both sides. The right side is strictly increasing in $t$, immediately forcing $t\ge t_*$. At equality the strictly deficient off-diagonal destinations receive no cross, and all four actual source caps are saturated, since every test $x_j^2$ is positive. This gives an alternative global lower certificate without assuming any within-group arrangement.

## 15. Provenance, controls and remaining scope

This append was authored by the RT research worker on 27 December 2026 after inspecting the protected supplier modules, the preceding source proofs and the current project library; the coordinating agent independently checked the heterogeneous Jensen step, physical rank-discount budget, directed Cauchy equality condition and exact polynomial/root algebra. The statements are repo-derived, and do not claim external peer review or world priority. Native formalization and formal source coverage remain governed by the main-repository frozen ledger.

The exact author replay checked 5,400 heterogeneous physical panels (1,443 with all branching numbers distinct), 16,200 compression inequality checks, 30,426 expansion/physical-cost checks, and 3,313 rank-uniform-target directional branch controls. The literal four-branch case was evaluated with exact rational arithmetic in $\mathbb Q(\sqrt{247265})$: root, binary cone equality, physical payments, tight probability, direct quartic certificate, and 1,819 actual simplex tests passed. Total 68,337 assertions. Finite controls corroborate but do not replace the universal proof. The arbitrary multi-group optimizer when incoming destinations themselves have varying ranks remains open. This settles the unrestricted effective incidence optimizer for the particular four-branch family, with the previously established written arbitrary-CPTP realization as a supplier; it does not settle unrestricted RT or newly kernel-formalize the full physical channel correspondence.

## 追加锚（本行以下为增补区）

## 16. Quantitative obstruction for a genuinely mixed-rank receiving group

The preceding rank-weighted compression has distinct lower and upper physical costs when the receiving group is heterogeneous in rank. Here the relaxed lower threshold is proved strictly unattainable in the tight pure directed branch, even for completely unrestricted original effective matrices. This is a new quantitative obstruction, not a repetition of the rank-uniform four-branch optimum. The full probability-pair/homogeneous quartic equivalence in [IncidenceRecoveryCone](https://github.com/the-omega-institute/trureturing/blob/dev/D5/S3/Quantum/Recovery/Projection/IncidenceRecoveryCone.lean) (inspected blob `f3fdd5832553773cfcb2c706204994a12571ebd5`) is the actual supplier. The preceding [FourTypeRankedFanIn](https://github.com/the-omega-institute/trureturing/blob/dev/D5/S3/Quantum/Recovery/Projection/FourTypeRankedFanIn.lean) (inspected blob `8d5044746286a1792663efb78bcb4c3d17373338`) proves the exact rank-uniform receiver case; the present theorem shows why the same relaxation cannot be exact for a mixed-rank sink.

**Theorem 16.1 (Quantitative mixed-rank sink gap).** Let one physical shared row contain finite nonempty groups A and B of distinct labels, each label i with positive integer branching n_i, reference k>=1, r_i=min(n_i,k), c_i=n_i r_i, physical denominator C_ii=c_i, C_ij=n_i k for i!=j (destination i, source j). Effective matrix B_ij>=0 (we write M below instead of B to avoid confusing group B). Source cap γ_g(t) is common within each group g. Let C_g=Σ_i∈g c_i, R_g=max r_i, E_g=k C_g/R_g, y_i=c_i/C_g. Assume at a candidate relaxed threshold $0<t_0<1$ every cap is nonnegative, and the caps are monotone nondecreasing on the full loss interval under consideration (including every actual candidate below the threshold), and for t∈[t0,1] we have γ_g(t)−γ_g(t0)<=L_g(t−t0), L_g>=0, and γ_g(t)<=Mmax for a common finite Mmax. Literal private singleton commitments satisfy these with affine caps γ_g(t)=1−D_g(1−t), D_g=sum of private physical own factors, L_g=D_g, Mmax=1. For t<t0 monotonicity suffices below.

Write U=E_B/C_A>0,V=E_A/C_B>0. At t0 let s0=1−t0, X=γ_A(t0)/C_A−s0, Y=γ_B(t0)/C_B−s0. Assume X,Y>0, X>U²Y, UV>1, and the relaxed binary bound is tight:
P=X+U t0>0, Q=Y+t0/U>0, P Q=1.
These are precisely the strict pure A→B relaxed branch, with c*=t0(P²/U²−1)>0, b*=0 reverse, a*=γ_A(t0)/C_A−U c*, d*=γ_B(t0)/C_B. By the prior exact binary calculation the relaxed compressed full gate is satisfied and its source budgets saturated. Since X−U²Y=P−U²/P>0, P>U, so c*>0. We assume group B genuinely mixed rank, pick any l∈B with r_l<R_B. All quantities below are explicit from the finite incidence and relaxed certificate.

Define W=P²+U, group probabilities
p_A=U/W, p_B=P²/W; q_A=1/(1+U), q_B=U/(1+U),
and individual probabilities p_i=p_g y_i, q_i=q_g y_i. All strictly positive, both sums one. Define α_A=q_A/C_A=q_B/E_B, α_B=q_B/C_B. Set
η=p_A c*>0,
Δ_l=q_B(R_B−r_l)/(k C_B)>0,
K=1+p_A α_A L_A+p_B α_B L_B,
Dmax=1+Mmax,
C1=1+p_B L_B/C_B+K/(Δ_l n_l k),
C2²=K Dmax/q_l.
Every actual nonnegative effective matrix M satisfying every source budget and the full probability-pair row gate at t∈[0,1] must have t>=t0, and with δ=t−t0 it satisfies
$
\eta\le C_1\delta+\sqrt{C_2^2\delta}.
$
In particular actual optimum has strictly positive gap
$
\delta\ge\left(\frac{\sqrt{C_2^2+4C_1\eta}-\sqrt{C_2^2}}{2C_1}\right)^2>0.
$
A simpler entirely rational lower bound whenever inputs are rational is min(η/(2C1), η²/(4C2²)). The result holds for any low-rank l, so one may maximize these lower bounds. This is a necessary bound for the unrestricted full original effective cone (arbitrary support, reverse edges and internal edges allowed), not merely for the restricted one-direction class. It establishes that the relaxed lower threshold from rank-weighted compression strictly underestimates the actual loss when the pure receiver is mixed rank. No assumptions about equality at an actual optimum.


**Proof.** At the relaxed root, the compressed full gate is tight at the group p,q above. Verify denominators explicitly:
t0+a* p_A = U(1+P)/W,
t0+c* p_A+d* p_B = P(1+P)/W.
Indeed X−U c*=P²Y, and P(Y+t0/U)=1, so these follow by direct expansion. Let z=Σ_i sqrt(p_i q_i)=sqrt(U/(W(1+U)))*(1+P). The preceding denominators equal z sqrt(p_A/q_A), z sqrt(p_B/q_B), respectively. Hence exact equality in the relaxed probability-pair gate. Because q_A/C_A=q_B/E_B=α_A, and d* source B own only, its weighted physical cost equality is
z² = t0+p_A α_A γ_A(t0)+p_B α_B γ_B(t0).

Now arbitrary actual M with physical m_ij=C_ij M_ij. For each source j∈A, q_i/C_ij ≤ α_A: own equality since q_j/c_j=q_A/C_A; incoming into any A other than self gives q_A r_i/(k C_A)≤α_A; incoming into B gives q_B r_i/(k C_B)≤q_B R_B/(k C_B)=q_B/E_B=α_A. Similarly j∈B has q_i/C_ij≤α_B since own equality, internal cross ≤α_B, reverse into A ≤q_A/E_A<α_B (strict UV>1). In particular every off-diagonal cross into the chosen low-rank l has deficiency at least Δ_l, regardless of source group, because α_B>=α_A (E_B>=C_B) and q_l/C_lj=q_B r_l/(k C_B). This uses exact destination-dependent physical weights, not same-rank approximations.

Define nonnegative source weighted slack
S=Σ_j p_j [α_{g(j)} γ_{g(j)}(t)−Σ_i q_i M_ij].
Its nonnegativity follows term by term from cap and coefficient domination. More explicitly S is sum of nonnegative unused-cap terms p_j α_g(γ_g−Σ_i m_ij) and nonnegative route deficiency terms p_j(α_g−q_i/C_ij)m_ij. Thus S>=Δ_l Σ_{j≠l} p_j m_lj.
The actual full probability-pair gate at fixed p,q says
f=t+Σ_ij q_i M_ij p_j−z²>=0.
By exact root equality above,
f+S=D(t):=(t−t0)+p_A α_A(γ_A(t)−γ_A(t0))+p_B α_B(γ_B(t)−γ_B(t0)).
If t<t0, monotonicity yields D(t)<0, impossible. For δ>=0, 0<=f,S<=D(t)<=Kδ. This is the key quantitative certificate, not an appeal to compactness.


The remaining step is stability of the full homogeneous quartic at this fixed row test. Define actual local denominators D_i=t+Σ_j M_ij p_j. All nonnegative for t>=t0>0. Since physical denominators C_ij>=1 and caps<=Mmax, M_ij<=Mmax; with t<=1 and Σ p=1, D_i<=Dmax. At fixed x_i=sqrt(p_i), the full probability-pair gate gives nonnegativity of the quadratic form on all real vectors v,
Q(v)=Σ_i D_i v_i²−(Σ_i x_i v_i)²>=0.
This is exactly the protected homogeneous quartic equivalence with fixed x (Σ x²=1), not only nonnegative-coordinate variation. At y_i'=sqrt(q_i), Q(y')=f. Evaluate Q(y'+u e_l)=f+2u (D_l y'_l−x_l z)+u²(D_l−p_l)>=0 for every real u. The ordinary quadratic discriminant inequality yields (D_l y'_l−x_l z)²<=f(D_l−p_l)<=f Dmax (also if quadratic coefficient zero, linear coefficient must vanish). Consequently
|D_l − z sqrt(p_l/q_l)| <= sqrt(f Dmax/q_l) <= sqrt(Kδ Dmax/q_l).
Here p_l/q_l=p_B/q_B; so z sqrt(p_l/q_l)=exact relaxed receiving denominator t0+d* p_B+c* p_A.

On the other hand the actual low-rank receiving denominator has own term
p_l M_ll=(p_B/C_B)m_ll<=p_B γ_B(t)/C_B;
and total offdiag incoming contribution
Σ_{j≠l} p_j M_lj = (1/(n_l k)) Σ_{j≠l} p_j m_lj <= S/(Δ_l n_l k) <=Kδ/(Δ_l n_l k).
Thus
D_l <= t+p_B γ_B(t)/C_B+Kδ/(Δ_l n_l k).
Combine lower PSD stability and this upper budget bound; subtract root background t0+p_Bγ_B(t0)/C_B. We obtain
p_A c*<=δ+p_B[γ_B(t)−γ_B(t0)]/C_B+Kδ/(Δ_l n_l k)+sqrt(Kδ Dmax/q_l)
<=C1 δ+sqrt(C2² δ).
Solving monotone quadratic in sqrtδ gives claimed exact lower gap. In particular if δ<min(η/(2 C1),η²/(4 C2²)), both summands <η/2, contradiction. Even δ=0 is impossible, proving sharp nonattainment without continuity/compactness; compactness of actual bounded matrices plus continuous t>0 gives separated minima, but quantitative theorem stronger. If group B rank uniform, low l does not exist and this particular obstruction disappears exactly where prior expansion was tight.


## 17. An exact three-distinct-rank physical gap

**Proposition 17.1 (Literal three-branch mixed-receiver obstruction with a rational gap).** Take k=3, shared branches (2,1,3), groups A={branch2}, B={branch1,branch3}. Private singleton counts 0 on A and 5 on each B label (unit private branching). Hence caps γ_A(t)=1, γ_B(t)=5t−4, L_A=0,L_B=5,Mmax=1. C_A=4,C_B=10,R_A=2,R_B=3,E_A=6,E_B=10,U=5/2,V=3/5, UV=3/2>1.
Relaxed branch X=t−3/4,Y=(15t−14)/10,P=(14t−3)/4,Q=(19t−14)/10. Root polynomial 266t²−253t+2=0, larger root t0=(253+sqrt61881)/532, with exact bracket 943/1000<t0<944/1000 (polynomial values −38766/10^6,+210176/10^6). Y>0 and X−U²Y=(64−67t0)/8>0, so strict branch hypotheses.
The chosen low-rank label l has n_l=r_l=1, q_B=5/7, q_l=1/14, Δ_l=1/21, Δ_l n_l k=1/7. K=1+p_B*5/14<2. Thus C1<16 and C2²<56. From P>(14*(943/1000)−3)/4>51/20 and P²<15/2, p_A=(5/2)/(P²+5/2)>1/4, c*=t0(P²/(25/4)−1)>3/100. Hence η>3/400. The simple bound gives δ>min(3/12800,9/35840000)>1/5000000. This is a rigorously positive algebraic relaxed-to-actual gap, no rounded root. The actual full cone must have loss at least t0+1/5000000 regardless of internal, reverse or multiple incoming routes. This example is not the exact optimizer; it isolates the obstruction in the truly different mixed receiving group. Prior four-type rank-uniform fan-in does not imply it.


## 18. Provenance, verification and scope

The new proof was developed on 28 December 2026 (SGT) after the research worker inspected the actual protected suppliers, preceding source manuscript and relevant project library. The coordinating agent and a separate same-family mathematical reviewer independently inspected the argument and returned PASS, including the rank-deficiency bound, full-quartic discriminant and the literal low-rank example. This is repo-derived work, not a claim of external peer review or world priority. Any native declaration coverage is governed by the main repository's frozen ledger; this source append is mathematical prose.

Exact rational replay passed 1,882 genuinely mixed-rank receiving configurations with constructed feasible original full-gate matrices, 2,939 low-rank-destination rank-slack checks and 2,939 full-quartic coordinate stability checks, totaling 95,153 assertions. It verifies the fixed relaxed certificate, exact slack decomposition, arbitrary feasible original physical costs, PSD coordinate inequality, actual denominator upper bounds and rational polynomial/root brackets. These finite controls corroborate rather than replace the universal proof. The underlying quantum finite-group realization and arbitrary joint CPTP correspondence remain previously established written suppliers, not newly kernel-formalized here. There is no general exact bidirectional mixed-sink optimizer or unrestricted RT solution claimed.

## 追加锚（本行以下为增补区）


## 19. Reversible Markov dual root and exact three-cap quantum incidence thresholds

Provenance: protected main dev 7f357757d7987b1173f22e9afef69a82a4b2db90; IncidenceRecoveryCone.lean blob f3fdd5832553773cfcb2c706204994a12571ebd5 and MixedRankSinkGap.lean prior #47673 blob 2d582c67c03cdd45aa813ac7158e02a30a8e5390. Read latest source manuscript docs/develop/theory/RT_MIXED_RANK_RECIPROCAL_COMPRESSION.md blob 137210f2bb537acdce3e92c03d20c54d20d4ed62 at source dev (#1390 merge 4396ad96…). Its existing arbitrary heterogeneous partition compression is exact when destination ranks are uniform and caps within each group common, with closed binary formula for two groups. Its Section 2 clips reciprocal pairs for a weighted total cost, not our capped-root Markov condition. The new family has three distinct actual cap groups, not compressible to two cap-homogeneous groups. Active main PR search recovery + rank inspected; unrelated mixed-reference cycle elimination exists. No world-priority claim; new project-scoped theorem.

**Theorem 19.1 (Exact reversible Markov root feasibility).**

Assume finite nonempty label set, positive branching n_i≥k>0, all reference ranks saturated. Let N=Σn_i, S=kN, q_i=n_i/N, t>0, cap_i≥0, h_i=t+cap_i/S. An actual effective row B_ij≥0 has destination i, source j, physical cost k n_i B_ij for every pair, and source cap Σ_i k n_i B_ij≤cap_j. Put M=t1 1ᵀ+B. The native IncidenceRecoveryCone rowProbability condition is equivalent to Σ_i p_i/(Mp)_i≤1 for every probability p by weighted Cauchy, since all M entries≥t. Homogeneity extends to any nonzero nonnegative p.

1. Universal lower bound. At fixed q, column budget gives Σ_i q_i M_ij≤h_j. Full pair gate gives (Σ√(q_i p_i))² ≤Σ h_j p_j. Taking unnormalized p_i=q_i/h_i² (or normalizing) yields F=Σq_i/h_i≤1, since LHS F² and RHS F. If h_i(t) strictly increases, there is at most one root F=1; this is a global necessary bound for the shared row, regardless of support.

2. At F=1 set r_i=q_i/h_i and R=Σ q_i/h_i². Then r positive probability. At equality all source budgets must saturate because the tight p*=q_i/(R h_i²) is strictly positive; pairing with q forces equality in the full gate. Equality of weighted Cauchy in the resolvent implies (Mp*)_i = sqrt(p_i*/q_i)*Σ√(p*_j q_j) = 1/(R h_i). Let K_ij=M_ij (h_i/h_j) r_j. Then Σ_j K_ij=1 by the row equality, and Σ_i r_i K_ij=r_j by column equality. Thus K is a nonnegative stochastic matrix with stationary measure r. Conversely any such K gives M_ij=(h_j/h_i)K_ij/r_j with exact weighted column sums h_j. Actual nonnegativity of B is exactly K_ij≥t (h_i/h_j)r_j. Substitute p_i=r_i x_i/h_i (arbitrary x_i≥0, nonzero) into resolvent; numerator/denominator becomes r_i x_i/(Kx)_i, and the gate reduces exactly to Σ_i r_i x_i/(Kx)_i ≤ 1. In fact M is automatically positive when actual floor holds, so no zero denominator on the full nonzero cone.

3. Exact reversible SDP: impose r_i K_ij=r_j K_ji, so K self-adjoint under <u,v>_r=Σ r_i u_i v_i. Then, with positive K from floor, full gate iff K is positive semidefinite in L²(r) (equivalently diag(r)K symmetric PSD).
Necessity: take x=1+εu with ε sufficiently small; expand weighted ratio through second order. Linear term Σ r_i(u_i−(Ku)_i)=0 by stationarity. Quadratic coefficient Σ r_i[(Ku)_i²−u_i(Ku)_i]≤0 by gate at ε=0 equality. For eigenvectors with real eigenvalue λ this is λ²−λ≤0, hence λ∈[0,1]. 
Sufficiency: K≥J where J acts as Jx=1Σr_i x_i, the orthogonal projection to constants; because constant eigenvector eigenvalue 1 and remaining eigenvalues nonnegative. For x>0 let D_i=x_i/(Kx)_i and T=D^{1/2}KD^{1/2}. It is self-adjoint in L²(r), positive semidefinite, entrywise nonnegative, and has positive eigenvector v_i=√(x_i(Kx)_i) with Tv=v. For any eigenpair choose a coordinate maximizing |w_i|/v_i; the nonnegative matrix and Tv=v give |λ|≤1, so T≤I. Since T≥D^{1/2}JD^{1/2}, this rank-one operator's nonzero eigenvalue is Σr_i D_i≤1. Boundary x≥0 follows continuity (actual floor). Therefore root feasibility restricted to reversible K is exactly the finite SDP defined by stationary, stochastic, floor and reversible PSD, with no approximation or continuum tests. Outside reversible K the same SDP is sufficient, not asserted necessary; general directed feasibility remains open.

4. Partition certificate inside SDP. For any partition P, define K^P_ij=r_j/r(P_i) if i,j in same block, else 0. Each is orthogonal projection in L²(r) onto block-constant space, nonnegative stochastic and stationary/reversible. Convex mixtures remain PSD and stochastic. Equivalent M^P_ij=(h_j/h_i)/r(P_i) for same block, else 0. Each has Σ_i q_i M^P_ij=h_j. Directly, for a block A with positive p mass, Σ_{i∈A} p_i/(M^Pp)_i=r(A). Sum≤1; for strictly positive p sum=1. By convexity of reciprocal and boundary by continuity any convex mixture whose entries≥t has full gate. Thus finite partition-mixture linear program suffices (arbitrary finite arity, not restricted to binary). The global partition alone gives rank-one M_ij=h_j/h_i; floor iff min h≥t max h. Explicit partition mixtures reach strictly past that failure.

**Theorem 19.2 (Exact literal three-cap global threshold).** Use reference k=1, one common incidence row with branch sizes n=(1,1,3), all saturated, and private unit singleton row counts m=(0,6,3) for sources 1,2,3. This is a literal integer incidence instance in earlier written finite-group/arbitrary joint CPTP reduction used explicitly by §6 theorem 6.1 of this volume (full channel assembly is written prior supplier, not native here). Total physical cap per source 1; each private unit singleton requires physical mass≥1−t by its scalar gate. Thus shared caps C_j(t)=1−m_j(1−t). With S=5, q=(1,1,3)/5, h_1=t+1/5, h_2=(11t−5)/5, h_3=(8t−2)/5. Root t* exactly solves
1/(5t+1)+1/(11t−5)+3/(8t−2)=1.
The domain of feasible t requires t≥5/6, and F strictly decreases. Exact interval lo=8763/10000, hi=8764/10000 gives F(lo)=3127684879250/3127290380917>1 and F(hi)=402353875/402369084<1. Root unique by continuity, positive residual caps. Every actual feasible incidence allocation obeys t≥t* by item 1 and the private cap requirements; all support allowed. 
At t* use 31/32 weight global partition plus 1/32 partition {1,2}|{3}. Let R12=r1+r2; M_ij=(h_j/h_i)(31/32+1/(32 R12)) for i,j∈{1,2}; for one endpoint 3 and other not, M_ij=(31/32)h_j/h_i; M_33=31/32+1/(32r3). To verify floor rigorously, use h_i(lo)≤h_i(t*)≤h_i(hi), R12≤Rmax=200416000/499327859, hence all diagonals≥1>hi. Offdiagonal M_ij lower bounds, in row-major order:
M12≥34600022387843/38351605760000,
M13≥194153/215280,
M21≥8027073932713/6613407334400,
M23≥194153/185616,
M31≥1668265/1603584,
M32≥1438183/1603584.
Every lower bound strictly exceeds hi by exact integer cross multiplication. Therefore M−t*≥0, each shared column physical sum equals C_j(t*) and each private singleton uses 1−t*. Full gate via item 4, so all source caps and all shared/private gates hold at t*. The exact global incidence loss is t*, not merely a relaxation lower bound. The reciprocal candidate alone fails at this t* since h2/h1≤46404/53815<lo. Thus the new partition-nonbinary solution actually expands beyond reciprocal criterion in a genuine integer global instance. Three distinct cap groups, source caps are functions of t; no two homogeneous cap-type compression asserted. Does not solve arbitrary global RT.

**Example 19.3 (Strict local partition extension).** k=1, n=(1,1,1), q_i=1/3; h=(9/10,11/10,99/97), t=41/50, r=(10/27,10/33,97/297), caps=(6/25,21/25,2919/4850) all in [0,1]. Mix 99/100 global plus 1/100 partition {1,2}|{3}. Exact M =
[[20097/20000,24563/20000,1089/970],
 [16443/20000,20097/20000,891/970],
 [873/1000,1067/1000,99/97]].
Minimum 16443/20000>41/50; reciprocal ratio 9/11<41/50. Exact BigInt replay checked root, all three physical columns, floor, and all 861 denominator/gate points on p-grid with denominator 40. Integer global instance tested exact root bracket and six interval row bounds, not numerical evidence. Independent review of the exact root, physical column and rational gate calculations passed.

**Theorem 19.4 (Nontrivial entangled-reference instance k=2).**

Strengthen literal global theorem to reference dimension two and heterogeneous actual saturated ranks: shared branches n=(2,2,3), private unit singleton counts m=(0,15,8). All shared branch ranks min(n_i,k)=2; each private rank1 gate still requires mass 1−t. Here S=14, q=(2,2,3)/7, h=(t+1/14,(29t−14)/14,(22t−7)/14). The exact optimal loss is the unique root
4/(14t+1)+4/(29t−14)+6/(22t−7)=1
on t≥14/15 (required by 15 private rows); strict monotonicity, root bracket lo=95416/100000, hi=95417/100000. Exact BigInt:
F(lo)=49666965437500/49666234681557>1,
F(hi)=98088204248500000/98088297686371447<1.
Choose 99/100 global plus 1/100 partition {1,2}|{3}; use R12≤973225000/1703874393 and h endpoint bounds to obtain offdiagonal M_ij lower bounds:
M12≥16755616327724019/17467417969375000,
M13≥17314506/17947975,
M21≥676860890259879/639658213906250,
M23≥34629012/34177325,
M31≥17768322/17489675,
M32≥16917417/17489675.
All strictly exceed hi by exact integer cross products; diagonals≥1. Reciprocal h2/h1≤105161/110448<lo, so reciprocal alone fails. Full private+shared physical incidence optimum and attainment as Theorem 19.2. This is a bona-fide dimension-two quantum reference with heterogeneous branching and three distinct cap classes; no global unrestricted claim, scalar proof written only pending native verification.

**Proposition 19.5 (Directed root Hessian obstruction).**

One might try dropping reversibility and using the second-order condition K* K≤(K+K*)/2 as a full SDP gate; this is FALSE even with positive physical matrix, bounded source caps and three active labels. Set k=1, n=(1,1,1), t=7/10, each cap=9/10; h_i=1, q_i=r_i=1/3, F=1. Let K be the circulant matrix with first row (35,24,41)/100 and subsequent rows (41,35,24)/100 and (24,41,35)/100. K positive doubly stochastic; M=3K has min 18/25>t, B=M−t nonnegative; every column sum B=9/10 exactly. Thus actual local source caps ≤1. At x=1 gate tight. On orthogonal-to-constant vectors K's conjugate eigenvalues have real part 1/40 and squared modulus 223/10000<1/40, so by circulant normality the entire quadratic Hessian condition is PSD and strictly positive on this nonconstant space. But at x=(0,22,28), full gate Σr_i x_i/(Kx)_i=681500/678461>1 (excess 3039/678461); by positivity, nearby interior x also fails. This exact three-label counterexample separates local tight-dual/Hessian feasibility from globally directed gate, showing the reversible qualification cannot merely be deleted. It is a counterexample to this particular natural relaxation, not to the existence of some other exact directed SDP.

Independent proof review passed the full reversible PSD necessity and sufficiency, both literal global incidence instances, 861 independent denominator-40 tests for the rational row, both sets of exact interval lower bounds, and the exact nonreversible circulant counterexample. The quantum realization and arbitrary joint CPTP correspondence are inherited written results, not new native formalization here. Neither the directed general gate nor unrestricted RT is settled.

## 追加锚（本行以下为增补区）

# RT §20 — canonical least-edge spectral test and strict partition-cone separation

Repository-first: protected dev actual files ReversibleMarkovIncidenceRoot.lean, ThreeCapPartitionThreshold.lean (merged #47709; native lower bound finite_root_lower), source-theories #1399 §19, file docs/develop/theory/RT_MIXED_RANK_RECIPROCAL_COMPRESSION.md. §19 proves reversible PSD equivalence and partition mixtures sufficient. This result eliminates the entire SDP variable search on the reversible slice and proves a genuine saturated integer incidence instance whose optimal gate is unattainable by any partition mixture, not merely reciprocal. Main active PR search incidence recovery showed only prior source-binding gaps and unrelated support proposals.

**Theorem (closed reversible root test).** Reuse §19 notation q_i>0, h_i>0, t in (0,1], sum q_i/h_i=1, r_i=q_i/h_i. Put K_ij=r_j N_ij, N_ij=(h_i/h_j)M_ij. Reversibility iff N symmetric. For i≠j set L_ij=t max(h_i/h_j,h_j/h_i) and N*_ij=L_ij; set N*_ii=(1−sum_{j≠i}r_j L_ij)/r_i. Define A*=diag(r) N* diag(r), J*=rr^T, C*=A*−J*. Then **a reversible full-gate row at root exists iff C* is PSD**. This is one explicit matrix, not an optimization. Proof: every reversible feasible N has offdiagonals N_ij≥L_ij, row r-sums 1. Let δ_ij=N_ij−L_ij≥0. Then x^T(A*−A)x=∑_{i<j}r_i r_j δ_ij (x_i−x_j)^2≥0. §19 full gate implies A PSD, and A−rr^T PSD by row normalization/weighted orthogonal decomposition. Hence C* PSD. Conversely if C* PSD then A* PSD; C*ii≥0 gives N*ii≥1≥t, hence all physical floors. N* symmetric with weighted row sums1, so K* positive stationary reversible. §19 PSD sufficiency gives exact full gate. Note C* row sums zero; x^TC*x=∑_{i<j}r_i r_j(1−L_ij)(x_i−x_j)^2. Diagonal floor automatic. For arbitrary finite labels this reduces feasibility to explicit signed weighted Laplacian positivity (principal minors, spectral certificate); not asserted for general directed rows.

**Strict separation of optimum from entire partition-mixture cone.** Literal k=1, one shared row n=(1,4,2), private unit singleton counts m=(0,4,10), total source budget1, S=N=7. Private gate forces cost≥1−t per singleton. Shared caps C_j=1−m_j(1−t); h=(t+1/7,(11t−3)/7,(17t−9)/7), q=(1,4,2)/7. Feasible t≥9/10; by prior §19 universal lower bound and monotonicity, t≥unique t* satisfying F(t*)=1 with F(t)=1/(7t+1)+4/(11t−3)+2/(17t−9). Exact bracket l=918537881714/10^12, u=918537881716/10^12. F(l)−1=72892381053146460571943963/43643770408752072969829270039428056037>0; F(u)−1=−10262487171134734121538001/5455471301149223496616508984121538001<0.

At t* h1>h2>h3>0 (exact from endpoint monotonicity). L_ij=t*h_i/h_j for i<j. Put e_ij=r_i r_j(1−L_ij). Exact rational interval arithmetic from [l,u] yields (coarse outward bounds): 2980/10^6<e12<2981/10^6; −1288/10^6<e13<−1287/10^6; 2314/10^6<e23<2315/10^6. To check C* PSD, use C*1=0, subtract x3 from all coordinates; remaining two-dimensional quadratic (e12+e13) a² +(e12+e23) b²−2 e12 ab. Leading coefficient≥1692/10^6>0; determinant e12 e23+e13(e12+e23)> (2980*2314−1288*(2981+2315))/10^12=74472/10^12>0. Thus PSD; exact optimum attained by canonical reversible matrix at t*, all caps saturate by symmetry and row normalization, private singleton exact costs. Physical finite-group/arbitrary CPTP reduction inherited written §6 and §19; no native full group/channel claim.

No partition mixture at t*. For three labels five partitions: global weight g, pair-isolating weights p12,p13,p23, singleton weight s≥0 summing1. Symmetric N_13=g+p13/(r1+r3), N_23=g+p23/(r2+r3). Physical floors require N13≥L13, N23≥L23. Multiplying by (r1+r3) and r2 respectively, summing gives (r1+r3)L13+r2 L23 ≤ g+p13+(r2/(r2+r3)) p23 ≤1. But exact interval arithmetic gives lower bound >1+6/1000 (actual ≈1.0061748734); contradiction. Thus entire partition-mixture LP is strictly smaller than reversible optimum even for genuine integer physical incidence. Not a statement about all directed K; full global lower bound still independent of support, giving actual exact optimum. This is project-first scoped theorem, no world priority claim.

Exact replay pseudocode: rational interval [a,b] with +[c,d]=[a+c,b+d], −=[a−d,b−c], × min/max of four endpoint products, / positive interval via reciprocal [1/d,1/c]. H_i intervals evaluate affine h_i at endpoints; R_i=[q_i,q_i]/H_i; P_ij=T*H_i/H_j; E_ij=R_i*R_j*(1−P_ij); assert E12 within [2980,2981]/1e6, E13 within [−1288,−1287]/1e6, E23 within [2314,2315]/1e6. For partition excess compute (1−R2)*P13+R2*P23−1, lower >6/1000. Root exact signs as above. All checks performed BigInt rational V8 in this agent; exact coarse witnesses are reproducible.
## 追加锚（本行以下为增补区）

## 21. Exact three-label directed root test and a necessarily nonreversible physical optimum

Repository-first: protected supplier D5/S3/Quantum/Recovery/Projection/IncidenceRecoveryCone.lean blob f3fdd5832553773cfcb2c706204994a12571ebd5, protected ReversibleMarkovIncidenceRoot.lean blob 1042e3051126d3633a4a64928177d3d75a57c6ac (theorem finite_root_lower and prior directed Hessian counterexample), NestedStarReferenceOptimum.lean blob 8350b935a52922a9489511e2e9fbd871705c9677 (quadratic_test). Source actual dev docs/develop/theory/RT_MIXED_RANK_RECIPROCAL_COMPRESSION.md at §20, PR #1403; main #47733. Source §19 Markov transformation and §20 canonical reversible PSD test are inherited. Current organization active PR search for incidence/recovery displayed only unrelated zeta-zero support, not this proof. No world-priority claim. The prior §19.5 counterexample excludes the Hessian-only test; we give the missing exact directed continuum gate and an instance for which every reversible optimizer fails.

**Theorem 21.1 (Exact arbitrary directed three-label Markov gate).** Let \(r_i>0\), \(\sum_{i=1}^3 r_i=1\), and \(K>0\) be an entrywise strictly positive \(3\times3\) matrix with row sums 1 and weighted stationary columns \(\sum_i r_iK_{ij}=r_j\). No reversibility hypothesis. For \(x\ge0\), \(x\ne0\), the directed gate is
\[
 \sum_i\frac{r_i x_i}{(Kx)_i}\le1.
\]
It holds for every such \(x\) **if and only if** the following finite tests hold:
1. \(H=(A+A^\mathsf T)/2-A^\mathsf T\operatorname{diag}(1/r)A\succeq0\), where \(A=\operatorname{diag}(r)K\). Since \(H\mathbf1=0\), equivalently \(H_{11}\ge0,H_{22}\ge0,H_{11}H_{22}-H_{12}^2\ge0\).
2. \(D_i=A_{ii}-r_i^2\ge0\) for each \(i\).
3. For each of the three distinct unordered pairs \(ij\),
\[
  \sqrt{D_i D_j}+\sqrt{A_{ij}A_{ji}}\ge r_i r_j .
\]
This is an exact finite test for every positive directed three-label row (not just the circulant subclass, not just local Hessian).

**Proof.** Put \(y=Kx\) and
\[
 P(x)=y_1y_2y_3-\sum_i r_i x_i\prod_{j\ne i}y_j,\quad
 Q(x)=\sum_i r_i(x_i y_i-y_i^2).
\]
Strict positivity of all denominators for nonzero nonnegative \(x\) makes \(P(x)\ge0\) equivalent to the gate; \(P(0)=0\). The crucial exact polynomial identity, valid for every real \(x\) and every real \(a\), is
\[
 P(a\mathbf1+x)=P(x)+aQ(x).
\]
Indeed \(K(a\mathbf1+x)=a\mathbf1+y\). The cubic coefficient cancels since \(\sum r_i=1\). The quadratic coefficient is \(\sum r_i(y_i-x_i)=0\) by stationarity. The linear coefficient is
\(\sum_i r_i(y_i-x_i)(\sum_j y_j-y_i)=Q(x)\), again by stationarity. The constant term is \(P(x)\). If the full gate holds, for each arbitrary real \(u\), all sufficiently large \(a\) yield \(a\mathbf1+u\ge0\), so \(P(u)+aQ(u)\ge0\) forces \(Q(u)\ge0\). Conversely, if \(Q\ge0\) on the full real space and \(P\ge0\) on the nonnegative boundary, then every nonnegative \(x\) has the decomposition \(x=a\mathbf1+u\), \(a=\min x_i\ge0\), \(u\ge0\) with a zero coordinate, hence \(P(x)\ge0\). Thus the Hessian condition plus all boundary gates is exact, rather than merely necessary. Since \(Q=x^\mathsf T H x\) and \(H\mathbf1=0\), the PSD test reduces to the stated 2x2 principal minor test by subtracting \(x_3\) from all coordinates. The singleton gate gives precisely \(D_i\ge0\). On the boundary \(x_i=u,x_j=v,x_\ell=0\), the two-term gate is
\[
 \frac{r_i^2 u}{A_{ii}u+A_{ij}v}+\frac{r_j^2 v}{A_{ji}u+A_{jj}v}\le1.
\]
After multiplying the two positive denominators, the quadratic is
\[
 A_{ji}D_i u^2+(D_iD_j+A_{ij}A_{ji}-r_i^2r_j^2)uv+A_{ij}D_jv^2\ge0.
\]
With nonnegative leading and constant coefficients, the exact nonnegative quadrant test is middle coefficient at least minus twice the square root of their product (including zero coefficients; prior native quadratic_test). This is exactly statement 3 after completing the square and using monotonicity of the square root. All faces accounted for. No restriction to a simplex grid.

At the saturated physical lower-bound root of §19, \(q_i=n_i/\sum n_i\), \(h_i=t+\gamma_i/(k\sum n_i)\), \(r_i=q_i/h_i\), and \(\sum r_i=1\). Its exact correspondence gives \(A\mathbf1=A^\mathsf T\mathbf1=r\), and physical nonnegativity iff
\[
 A_{ij}\ge tr_i r_jh_i/h_j .
\]
These inequalities imply strict positivity because \(t>0\). Thus Theorem 21.1 is a finite semialgebraic description of the entire directed feasible set at the saturated three-label root, with no continuum probability constraint or assumed support. Writing \(A_{ij}=s_{ij}\pm d\) in cyclic orientation parameterizes all offdiagonal stationary matrices (one circulation \(d\), three symmetric coefficients), with diagonals forced by row sums. One may use the finite semialgebraic test in these four variables. The theorem does not assert that an explicit least-edge point always optimizes arbitrary directed matrices or that a three-label test controls larger arity; the cubic shift identity specifically uses degree three.

**Theorem 21.2 (Literal optimal threshold strictly beyond the entire reversible cone).** Take \(k=1\), one shared row with branchings \(n=(5,7,2)\), and private unit singleton multiplicities \(m=(21,6,18)\). Every source total physical budget is 1. Private singletons force each mass at least \(1-t\), hence shared caps \(C_j(t)=1-m_j(1-t)\), and feasible loss requires \(t\ge20/21\). Here \(S=14\), \(q=(5,7,2)/14\),
\[
h=((35t-20)/14,(20t-5)/14,(32t-17)/14).
\]
The exact unrestricted scalar incidence minimum is the unique root \(t_*\) of
\[
 5/(35t-20)+7/(20t-5)+2/(32t-17)=1
\]
on \(t\ge20/21\). This is a global lower bound for all effective matrices, by §19's native finite_root_lower and private singleton caps. The function is continuous and strictly decreasing there. Exact bracket
\[
  l=96324233818079/10^{14}<t_*<u=96324233818080/10^{14}.
\]
The signs of \(F(l)-1\), \(F(u)-1\) are respectively
\(11461314273050521223859650727/845066509294766611519370480667526140349273>0\) and
\(-1232139788536541264029/206315065745805563939211653728764029<0\).
All caps positive, and \(h_2>h_3>h_1\). At the root put \(r_i=q_i/h_i\),
\[
 L_{12}=tr_1r_2 h_2/h_1,\qquad L_{23}=tr_2r_3 h_2/h_3,\qquad L_{13}=tr_1r_3 h_3/h_1,\quad s=3/2500 .
\]
Choose actual stationary directed matrix
\[
 A=\begin{pmatrix}
 r_1-L_{12}-L_{13}&L_{12}-s&L_{13}+s\\
 L_{12}&r_2-L_{12}-L_{23}&L_{23}\\
 L_{13}&L_{23}+s&r_3-L_{13}-L_{23}-s
 \end{pmatrix}.
\]
Its row and column sums are exactly \(r\), and its nonzero circulation makes it genuinely nonreversible. All offdiagonal floors hold directly except the reduced \(A_{12}=L_{12}-s\); its positive excess over the literal physical floor \(tr_1r_2 h_1/h_2\) is rigorously greater than \(12/1000\). The diagonal residuals \(D_i=A_{ii}-r_i^2\) are all positive by exact interval evaluation, so diagonal floors hold since \(t<1\).

Theorem 21.1 applies. Exact rational interval evaluation with the displayed root bracket gives
\[
 1157/10^6<H_{11}<1158/10^6,\quad
 68/10^6<H_{22}<69/10^6,\quad
 -237/10^6<H_{12}<-236/10^6.
\]
Hence determinant \(>(1157\cdot68-237^2)/10^{12}=22507/10^{12}>0\). The three two-coordinate boundary tests have the following entirely rational lower witnesses, in units \(10^{-6}\): for pairs \(12,23,31\) respectively, \(\sqrt{D_iD_j}>(297,238,944)\) and \(\sqrt{A_{ij}A_{ji}}>(178669,71166,51816)\), while \(r_i r_j<(178918,70997,52751)\). Squaring the nonnegative witnesses verifies every bound by exact rational interval operations; the sums are strictly larger than the corresponding upper bound. Thus the complete directed gate holds. Set \(K_{ij}=A_{ij}/r_i\), \(M_{ij}=(h_j/h_i)A_{ij}/(r_i r_j)\), and \(B=M-t_*\). All entries of \(B\) are nonnegative by floors. Because \(A\) has column sums \(r_j\), \(\sum_i q_i M_{ij}=h_j\) and physical column masses equal \(C_j(t_*)\). Under the exact Markov transformation in §19 the row gate is the original effective full probability-pair condition. All private singleton gates are attained with mass \(1-t_*\). Therefore the global lower bound is attained without support relaxation.

But no reversible optimum exists. In the canonical reversible minimum-edge test (§20), the offdiagonal symmetric entries are \(L_{12},L_{23},L_{13}\) and the diagonal entries are forced by row sums, giving \(A^{\rm rev}\). Write \(C=A^{\rm rev}-rr^\mathsf T\). An exact rational interval gives the principal determinant
\[
 C_{11}C_{22}-C_{12}^2<-35/10^9<0.
\]
Thus the canonical reversible PSD certificate fails and §20 proves every reversible candidate at this root impossible. This is not merely failure of a partition mixture or reciprocal route: **all reversible effective matrices at the global optimum are excluded**, while an explicit directed optimum attains the same universal lower bound. It is a genuine integer physical incidence instance (all shared ranks saturated and private material actual). The underlying finite-group construction and arbitrary joint CPTP reduction are inherited written results, not re-formalized here. Does not settle the general mixed-rank, multiple shared-row, or unrestricted RT optimizer.

**Replay and scope.** Exact BigInt rational intervals use endpoint min/max for products and reciprocal positive intervals; root signs, ordering, floor, residual signs, Hessian entries/determinant, all six squared boundary witnesses, all three sum comparisons, and reversible determinant tested with exact fractions. No floating point in proof. Separate exact 3,741 stationary positive rational panels, 29,928 signed translation identities, 769 full finite certificates checked against 69,979 explicit simplex grid tests, all 2,972 failed certificates independently generate exact violating x (including 60 passing Hessian but failing a boundary), all PASS. These controls corroborate but do not replace the universal proof. Native proof scope is reported separately.

Independent review: outward rounded integer interval arithmetic at 10^40 grid independently verifies root signs, positive entries, six radical witnesses, determinant bounds, and all floors. The stationary shift identity and boundary necessity/sufficiency re-derived, prior reversible Loewner argument rechecked; PASS. Native scope does not imply the full quantum channel assembly.

## 追加锚（本行以下为增补区）

## Arbitrary-size sharp robust stationary common-flux threshold
2026-12-28 16:08 SGT. New written theorem, distinct from protected dev three-label exact gate and literal #47753/#47759, source #1407 and #1384 mixed-rank compression. Live protected dev supplier DirectedThreeRoot.lean blob a50d2170dd868609a179c83171619d49284b6099, ReversibleMarkovIncidenceRoot.lean blob 1042e3051126d3633a4a64928177d3d75a57c6ac. Active source title RT search showed #1407, #1403, #1384, #1367 closed; this is a distinct arbitrary-cardinality robust classifier. The uniform directed cycle special case is classical D-type map positivity, e.g. Hou, Li, Poon, Sze, "A new criterion and a special class of k-positive maps" (LAA 2015), Proposition 6.2; no world priority claimed for weighted extension without fuller literature review.

### General sufficient criterion

Let I be a finite nonempty set, r_i>0 with sum r_i=1, K nonnegative row stochastic with stationary r, a_i=K_ii>0, w_i=r_i/a_i. Define G_K(x)=sum_i r_i x_i/(Kx)_i for x_i>0. The claim is

    sum_i w_i - min_i w_i <= 1  ==>  G_K(x)<=1 for all positive x.

Proof. Write x_i=exp(z_i), D_i(z)=sum_j K_ij exp(z_j-z_i)>0, P(z)=prod_i D_i(z)*(1-sum_i r_i/D_i(z)). Expand by all row-choice functions f:I→I. Let E_f(z)=sum_i(z_f(i)-z_i), A_f=prod_i K_i,f(i), and W_f=sum_{i:f(i)=i} w_i. Then exactly
    P(z)=sum_f A_f (1-W_f) exp(E_f(z)).
Indeed the first product gives each row-choice term; the i-th subtraction cancels the i-th row factor, and can be represented by f(i)=i, dividing by a_i>0. This remains valid even when an off-diagonal entry vanishes: the formula uses no division by such entries. For f≠id the fixed set omits at least one index, so W_f≤sum w−min w≤1. Thus all nonidentity coefficients are nonnegative. The identity term is constant E_id=0, regardless of its sign. Since exp(u)≥1+u, P(z)≥P(0)+Σ_f A_f(1-W_f)E_f(z)=P(0)+directional derivative dP(0)[z].
Row stochasticity yields D_i(0)=1 and P(0)=1−Σr=0. Differentiating finite products in any direction z gives D'_i(0)=Σ_j K_ij z_j−z_i. Therefore dP(0)[z]=Σ_i r_i D'_i(0)=0 by stationarity. Hence P(z)≥0. The full nonnegative orthant quartic follows by continuity (see physical attachment below); no denominator defined at zero is needed.

### Exact arbitrary-size robust common-flux classification

Now n=|I|≥2, and fix 0<q<min_i r_i, prescribe a_i=1−q/r_i. K may be arbitrary stationary row-stochastic with this diagonal. Then all such K, even restricted to strictly positive K, have full gate iff
    F_r(q):=Σ_i r_i²/(r_i−q) − min_i r_i²/(r_i−q) ≤1.
Sufficiency is the previous theorem. For necessity, take the directed Hamilton cycle C with diagonal a_i and offdiagonal C_i,i+1=q/r_i; every row totals 1 and weighted incoming offdiagonal flux q balances the outgoing q. Choose k attaining min w. Positive ratios t_i=x_{i+1}/x_i may have any positive values with product 1. Set t_i=ε for i≠k, t_k=ε^{−(n−1)}; reconstruct positive x. Then G_C(x) is Σ r_i/(a_i+(q/r_i)t_i), tending to Σ_{i≠k} w_i>1 as ε↓0. Thus some finite positive x violates the gate. To require strict positivity even for n>2, perturb C towards U, where U_ii=a_i and U_ij=q/((n−1)r_i) for j≠i. U is positive, row stochastic and stationary with r: weighted incoming/outgoing q. For sufficiently small δ>0, K=(1−δ)C+δU is strictly positive and still violates at the same x by continuity. This proves necessity for the universal dense class, and also gives exact iff for the single weighted directed cycle C. No fixed K general iff claimed: many positive K pass outside the robust range.

The threshold q_*(r) is unique: F_r(q)=max_k Σ_{i≠k} r_i²/(r_i−q), continuous and strictly increasing on [0,min r), starts at 1−min r<1 and tends to ∞ (choose excluded k distinct from one with minimal r). Thus universal positivity holds precisely for q≤q_*(r); uniform r=1/n gives q*=1/n². Asymmetric example r=(1,2,3,4)/10, exact bracket 29719825/10^9<q*<29719826/10^9; rational comparison replay sealed. No approximate decimal is a proof.

### Actual physical row gate attachment

Given any finite I and positive h_i,r_i, set M_ij=(h_j/h_i)K_ij/r_j and B=M−t, 0≤t≤min M for physical nonnegative B (strictly positive K ensures such positive t exists). Assume K positive. The weighted form Q(u,v)=Σ_i r_i(Ku²)_i v_i²−(Σ_i r_i u_i v_i)^2 is nonnegative for all real u,v iff G_K(p)≤1 for all positive p. Forward: for p>0 set u_i=√p_i, v_i=u_i/(Kp)_i; Q=G−G²≥0 implies G≤1. Reverse: for p=u² nonnegative, extend G bound to p≥0, p≠0 by continuity since K positive. Weighted Cauchy with α_i=√r_i u_i/√(Kp)_i and β_i=√r_i√(Kp)_i v_i gives (Σ r_i u_i v_i)^2≤G_K(p)Σ r_i(Kp)_i v_i². For u=0 trivial. Sparse K may instead obtain Q by approximating all u coordinates away from zero and continuity of Q itself.
Exactly substitute u_i=x_i√(h_i/r_i), v_i=y_i/√(h_i r_i) into Q to get Σ_i,j M_ij x_j² y_i²−(Σ_i x_i y_i)^2, i.e. the actual IncidenceRecoveryCone.rowQuartic t B. Invertible scaling, and actual library quartic_all_iff_probability proves equivalence with rowProbability for all prob p,q. This is the same exact transformation already native for Fin 3, now valid for arbitrary finite cardinality. It is not a claim that arbitrary integer branching/source caps induce common flux, or that every positive K within physical floor set fails above q*. A robust stationary gate classification, not full global optimizer or channel-level proof.

### Exact replay

Independent exact Fraction calculations in dec28e-rt-common-flux-replay.py: Python EXIT0, 720 heterogeneous profiles n=2..7, 231 robust passes, 489 failures each with explicit rational x and strictly positive rational K; 5,109 cycle gate checks, 4,620 dense passing gate checks, 34,440 row-choice coefficient maps and 720 exact value/gradient identities. Asymmetric threshold bracket checked exactly. Controls supplement proof; no numerical inference about global validity.

Independent mathematical and rational review PASS: 600 heterogeneous profiles n=2..7, 198 universal-range passes, 402 sparse and strictly positive perturbation violations; 996 cycle and 996 dense gate replay checks; 7,175 row-choice monomials and 75 polynomial value/gradient identities. Scope remains the universal stationary common-diagonal-flux local gate, not the unrestricted RT problem.

## 追加锚（本行以下为增补区）

