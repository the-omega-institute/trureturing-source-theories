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
