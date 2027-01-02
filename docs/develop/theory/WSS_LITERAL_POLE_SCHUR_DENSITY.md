# Eliminate literal Fibonacci harmonic poles: non-WSS lower density above 15.44%

## Statement, evidence, prior and scope

Let W be the set of Wall–Sun–Sun primes and λ=liminf_{X→∞}|Wᶜ∩[0,X]|/π(X). For the actual two Fibonacci determinant kernels, using both retained regular and retained literal pole nodes, the following unconditional bound holds:

 λ ≥ 4682796954480956771946288869 / 30327679903281743862163150650 > 193/1250 = 15.44%.

Sections 1–5 establish the slightly weaker preliminary fraction with the same threshold; Section 6 retains all zero-scaled regular nodes and gives the final displayed fraction. These are one structural dossier, not separate results.

This is a new WSS-specific structural rank/determinant argument, not a choice of tighter numerical parameters. It exceeds the previously established >12.03% and is ~3.79 times the published Nishibuchi >4.07%. No claim of existence/nonexistence of WSS primes, Wall's universal lifting conjecture, or any other public open-problem first closure.

Prior credit: Yuta Nishibuchi arXiv:2612.24870v2, https://arxiv.org/html/2612.24870v2, Lemmas 2.1–2.4 and 3.1, Thm 1.2, Matsusaka/Bachmann determinant and Sun/Williams Fibonacci harmonic congruence. Vitaliy Ogarko arXiv:2612.36233v2, https://arxiv.org/html/2612.36233v2, §3.2 and §8.2 already use pole Schur elimination in the different base-2 Wieferich determinant; §§4,6.3,7 are already credited for dyadic, reflection and scale mixing. We transfer the pole cancellation to both actual Fibonacci kernels with the split/inert and opposite parity boundary arithmetic. The previous WSS-specific result omitted the pole nodes entirely. Targeted public searches for WSS/Nishibuchi/Schur/pole/determinant and 15% returned no corresponding WSS result; bounded priority screen, not absolute history.

Repository-first protected source-theories/dev: WSS_COMPLEMENTARY_PARITY_DETERMINANT_DENSITY.md blob 178356cb12e80c259330598dac54664a59f59545; WSS_UNCONDITIONAL_PARITY_RANK_BASELINE_DENSITY.md d4bf7fab6c86b15e1d64b1454e5c2632d8e8a057; WSS_DYADIC_DETERMINANT_DENSITY.md a1771b213c8e4a7930275c2aa6ee6783649a77b0; WSS_REFLECTED_DETERMINANT_DENSITY.md 89a765dfb1a283adb307074a04615c92e1d2c0df; WSS_DOUBLE_REFLECTION_DENSITY.md bcbd6043e1b14b8c5914760a5c4fe1b378a7c47b. Protected previous #2082,#2094,#2127,#2135,#2140,#2141 and native #48606 are not re-claimed; prior current books example-primer/en/ch02-lucas.md e4f61e257a32e430fdd2d5f33c9e4005daf77ea5 explicitly separates WSS existence. The same actual companion harmonic matrix and parity rank baseline apply, no RH assumption. The proof below and exact replay are written-level, not new Lean.

## 1. Actual retained square-distinct regular and pole nodes

Use the prior theta=2/3, legal L multiple 3, I={odd 1≤x≤4L/3}∪{even 2≤x≤2L/3}. For either kernel D(x,j)=S_{3,1,0}(x,j)−S_{5,c,opp}(x,j), with (c,opp)=(1,0) original or (2,1) companion and
 S_{d,c,opp}(x,j)=Σ_{k∈Z, |dk−c|<dx, k≡x+opp (mod2)} (d/|dk−c|)^j.
The actual K_xy=2x(D(x,1)−D(y,1))/(y²−x²) offdiagonal, K_xx=D(x,2). Normalize on p-unit rows to symmetric S_xy=K_xy/(2x) and S_xx=D(x,2)/(2x). Both original integer-cleared A and companion A are nonsingular with unchanged upper determinant budget G=89/27.

For p≥7, define shape i=1 for original split p≡±1 mod5 or companion inert p≡±2 mod5, else shape i=2. Put (α,β,τ_o,σ,d,ε)=(1/5,1/3,2/3,+1,5,−1) for shape 1, and (1/3,3/5,2/5,−1,3,+1) for shape 2. Here σ is the boundary identity sign and ε the sign of the new pole contribution; ε=−σ. Let
 J={x∈I: x<τ_o p if x odd, x<αp if x even},
 T={y positive even: αp<y<βp}, P=T∩I.

By Nishibuchi Lemma 2.3 and protected complementary analogue, every denominator of D(x,j) is a p-unit for x∈J, and x±z are p-units for distinct x,z∈J; y±x are p-units for y∈T,x∈J. All indices in J∪T are strictly less than p and nonzero. Distinct y,z∈T have distinct squares modulo p: differences nonzero with absolute value<p, while sum is even and <2p, so cannot equal p or 2p. All J and T indices are disjoint (T even, regular even <αp). Consequently every two distinct retained indices in J∪P have distinct squares modulo p, regardless of collisions with nodes OUTSIDE the retained set.

For p²>10L and y∈P the literal boundary D(y,j) has **exactly one** term at a denominator divisible by p. For shape 1, y∈(p/5,p/3) is even. The d=3 term is unit because its least positive pole denominator is p with cutoff y>p/3. The d=5 term, either c=1 same parity for p≡±1 or c=2 opposite parity for p≡±2, has exactly one denominator p: positive e=p is in one of the two allowed residues ±c with the required odd parity, never both, and e<5y<5p/3 excludes all higher positive multiples of p. Thus residue −5 in pD(y,1), −25 in p²D(y,2). Shape 2 has y∈(p/3,3p/5), even; d=3 contributes unique e=p since 3y<9p/5, while d=5 first allowable pole is e=3p and absent since 5y<3p. Thus residues +3 and +9. In both shapes write
 u_y=pD(y,1)≡ εd (mod p), v_y=p²D(y,2)≡ εd² (mod p).
All unlisted denominator terms are units, so this is exact and no cancellation is possible. The p²>10L condition is more than sufficient for the prior clearing rule (p²>ML, M=10/3), and all relevant p/L supports below are bounded away from zero.

## 2. Actual diagonal Schur pivot removes the corresponding harmonic factors

Use the prior exact p-exponents w_x(p)∈{0,1} in L_x for p²>10L, with w_y(p)=1 for every y∈P since it has a pole. For x∈J let λ_x=p^{w_x(p)} mod p (so either 1 or 0). We include even if w_x=1 because of collisions with omitted indices. The retained submatrix of actual integer A, after invertible local row and column diagonals removing the p-unit parts of L_x and row factor 2x (allowed since retained x<p), reduces to the matrix B on J∪P given by
 B_ab = p^{w_a+w_b} S_ab mod p.
No change to full A, and no assertion that rows outside retained are p-units.

The P-block is diagonal modulo p: for y≠z in P, denominator z²−y² is unit, D(y,1),D(z,1) have valuation ≥−1, so p² S_yz≡0. The diagonal B_yy=v_y/(2y)≡εd²/(2y), nonzero. For a∈J,y∈P,
 B_ay=B_ya≡−λ_a εd/(y²−a²).
These formulas hold even when a is cleared by p and λ_a=0. In particular the P-pivot is invertible and its Schur correction on a,b∈J is
 (B_{J,P}B_{P,P}^{−1}B_{P,J})_{ab}
 = λ_a λ_b Σ_{y∈P} ε·2y /[(y²−a²)(y²−b²)].

On J×J, the protected prior identity valid for all same-parity (a,b), and for all (a,b) when p∈W, is
 S_ab ≡ σ Σ_{m∈T} E_{a,1}(m)O_{b,1}(m)/(2a)
      = Σ_{m∈T} ε·2m /[(m²−a²)(m²−b²)].
This equality includes the diagonal because O_{a,2}=-4ma/(m²−a²)². For opposite parity and ordinary non-WSS p, the actual correction is −2σ(H_a−H_b)/(b²−a²), where H_a sums 1/k over αp<k<βp with k≡a mod2. It vanishes for same parity independently, and for all parities in W by Nishibuchi Lemma 2.1. Thus the formula on the needed blocks has no missing hypothesis.

The Schur correction subtracts **exactly** the terms indexed by P. After elimination the remaining regular block is a sum of at most |T\P| rank-one matrices (on both sides still multiplied by λ_a,λ_b), on J when p∈W or on either single-parity subset J_ε for arbitrary p. In particular for either such regular set R, retaining R∪P,
 rank(A_{R∪P} mod p) ≤ |P|+|T\P|=|T|.
This is the new rank estimate: previous proof retained only R and paid |T|, so every added pole node raises the final determinant corank lower bound by two. Importantly the proof does NOT require that P have no square collisions with omitted rows. Restoring a missing row and column increases rank by at most two, regardless of interactions, and the full A is nonzero integer matrix. Therefore
 v_p(det A)≥max(0, 2|R|+2|P|−|T|−L).
For all primes choose R the larger of the two regular parity sets; for W choose R=J. No independence assumption or synthetic WSS prime used in this proof.

## 3. Corrected profiles and disjoint contributions

For x=p/L let O_i=min(2/3,τ_{o,i} x/2), E_i=min(1/3,α_i x/2), t_i=(β_i−α_i)x/2, and
 z_i=max(0,min(1/3,β_i x/2)−α_i x/2).
Then |J_odd|=L O_i+O(1), |J_even|=L E_i+O(1), |T|=L t_i+O(1), and |P|=L z_i+O(1). The new profiles are
 h_i'=max(0,2(O_i+E_i+z_i)−1−t_i),
 b_i'=max(0,2(max(O_i,E_i)+z_i)−1−t_i).
Their values are zero for x≤2/3; indeed E_i+z_i=min(1/3,β_i x/2), so h1'≤(14/15)x−1 and h2'≤(13/15)x−1 before positive part. Thus these lower bounds are disjoint from the protected second-order reflection contribution over p/L∈[2/123,2/3], and from the fixed prime 2 for L large. They REPLACE the old b/h profiles; do not add both. Their support is contained in [0,15] (for x≥15, z_i=0, t_i≥1). The prior large-prime threshold p²>10L holds whenever the profiles are positive, for all sufficiently large legal L. Rounding errors O(1) in each prime's valuation cost O(L), asymptotically negligible.

Because the two matrices exchange shape labels, average them before any density test as before. Put bbar'=(b1'+b2')/2 and q'=(h1'+h2'−b1'−b2')/2≥0. With B'=∫bbar', prior G=89/27, fixed-2 lower 77/250 and reflected average lower 69041/10^6, PNT and exact same legal scale argument give
 limsup_{L→∞ legal} (1/L)Σ_{p∈W} q'(p/L)log p
 ≤ G−B'−77/250−69041/10^6.
No double counting; bbar' baseline counts the actual same-parity Schur lower bound even for W, and the remainder q' is additional W-only rank gain.

## 4. Exact certificate with unchanged finite dilation parameters

Use the exact previous θ=2/3, scales s_j=(7/32)^j (j=0,...,4), weights s_j/Σs_j, cutoff R=79/6, cap221/500, and f(x)=min(cap,running max of Qmix(x)), Qmix(x)=Σ_j q'(x/s_j)/Σ_j s_j. Base L multiples 3·32^4 make all five dilates integral legal multiples of3. Same finite dilation normalization, nearest-base rounding, Abel nondecreasing test/PNT from Jan2 prior apply exactly. Let H=∫_0^R min(f,Qmix), F=∫_0^R f>0.

The exact rational replay independently constructs all min/max affine breakpoints and integrates:
  B'=31/99, G=89/27, ∫q'=13205/3696;
  H=66431874669660547277438759/18956704449614850293760000;
  F=566349970062682515021803/97350022850496430080000.
Then
 λ ≥ (H+B'−G+77/250+69041/10^6)/F
   = 4682796954480956771946288869/30328040896856648679417550650
   >193/1250.
This changes no dilation or threshold optimization parameter from prior 12.03% proof. The exact arithmetic test checks 543 affine quarter points, 46 mixed knots, 56 test and minimum knots, and 55 legal dilations. Fixed dyadic and reflected constants are from prior independently audited exact analytic results, not recomputed or increased.

## 5. Exact literal full-matrix replay

The standalone standard-library replay independently builds BOTH actual original and companion rational boundary matrices, applies the literal clearing exponents, and reduces all entries modulo p; it does not merely test the formal low-rank matrix. For L=24,36,48,60,90, primes sampled deterministically around all profile changes and each residue class mod5, it confirms exact unique pole residues, square-distinct retained set, diagonal pivot invertibility, every regular/pole cross entry, the full regular identity including opposite-parity correction, and exact Schur subtraction. It explicitly checks actual full-matrix unconditional coranks and the conditional rank after synthetically deleting the parity residual; the latter is a test of the algebraic implication, not a claimed actual WSS prime. It includes scaled regular rows and pole squares colliding with OMITTED nodes, verifying the scope. Untouched run EXIT0: 362 panels, 940 actual pole nodes, 34,712 regular/pole entries, 789,293 exact Schur congruences, 1,086 rank checks, 1,546 scaled regular nodes, 710 pole collisions with omitted nodes, 1,261,584 full cleared matrix entries. Density replay EXIT0. Independent audit required before publication.

## 6. Full regular set: exact zero-scale rank refinement (final version)

The same Schur pivot gives a stronger unconditional result than retaining only the larger regular parity. Keep all J∪P. Let U={a∈J:w_a(p)=0}, U_o,U_e its odd/even subsets, and m=|T\P|. The Schur complement on J is supported only on U×U, because each entry in Section 2 carries λ_a λ_b, and λ_a=0 for every p-cleared regular node. On U×U it is the sum of m rank-one harmonic factors plus the parity correction. The latter vanishes on each diagonal parity block, and its two rectangular mixed-parity blocks have ranks at most min(|U_o|,|U_e|) each. Therefore its total rank is at most 2min(|U_o|,|U_e|) for an arbitrary prime; it is zero when p∈W. Independently the whole Schur complement has rank at most |U|. Thus
 rank(A_{J∪P} mod p) ≤ |P|+min(|U|,m+2min(|U_o|,|U_e|))
for arbitrary p, and ≤ |P|+min(|U|,m) for p∈W. Restoring omitted indices costs at most two rank units each as before. This new bound is at least as strong as Sections 2–3: |U_o/e|≤|J_o/e| and 2|J|−2min(|J_o|,|J_e|)=2max(|J_o|,|J_e|). We do not discard the scaled-to-zero regular rows of either parity.

Exactly, for a∈J all boundary denominators are units, so the prior w'_a(p)=0. The same actual integer clearing weights are therefore zero precisely under the strict conditions
 odd a: a+2L/3<p and a/2+2L/3<p;
 even a: a+4L/3<p.
Write u_o=limiting |U_o|/L, u_e analog, with rounding O(1/L). In shape i they are directly the original g zero-weight cutoffs:
 u_o=(1/2)max(0,min(4/3,τ_{o,i}x,x−2/3,2x−4/3));
 u_e=(1/2)max(0,min(2/3,α_i x,x−4/3)).
Put j=O_i+E_i, z=z_i, m=t_i−z_i≥0, u=u_o+u_e. Then the final profiles are
 h_i*=max(0,2j+z−1−min(u,m)),
 b_i*=max(0,2j+z−1−min(u,m+2min(u_o,u_e))).
Here h_i*≥b_i*≥0. Both are still zero for x≤2/3 since 2j+z≤(14/15)x in shape 1 and ≤(13/15)x in shape 2 (use 2j+z=2O_i+E_i+(E_i+z_i), O_i≤τ_o x/2, E_i≤α_i x/2, and E_i+z_i=min(1/3,β_i x/2)). They vanish for x≥15: all J=I, U=J, P=∅, and t_i≥1, so both positive parts are zero. Thus the same disjointness with reflected and prime-2 budgets holds. All previous rounded prime-count/valuation arguments apply using h*,b* IN PLACE of h',b' (not in addition).

For the final exact certificate use again the unchanged θ, five scales, R and cap from Section 4, but the new q*=(h1*+h2*−b1*−b2*)/2. Exact rational piecewise-affine integration now gives
   B*=3901/11088, G=89/27, ∫q*=311/88;
   H*=9385490106786118550765537/2708100635659264327680000;
   F*=566343228819453666893803/97350022850496430080000.
The exact fraction (H*+B*−G+77/250+69041/10^6)/F* is
   4682796954480956771946288869/30327679903281743862163150650 >193/1250.
The numerical improvement over Section 4 is tiny, but the rank theorem is strictly stronger, including explicit actual finite gain panels. This is not claimed to be the best possible test nor a separate solved problem. Final exact density replay verifies 798 affine quarter checks, 71 mixed knots, 81 test/minimum knots, 55 legal scale rows; the preliminary certificate remains separately reproducible.

Final full literal replay (same 362 panels) EXIT0: all Section 5 counts retained; additionally 1,448 refined checks covering exact U parity cutoff membership, actual retained rank, conditional synthetic rank and full unconditional corank; 31 panels had a strictly higher integer determinant corank lower bound than the preliminary same-parity Schur bound. This confirms structural improvement and scope without treating finite samples as density evidence.
