# Second-order common reflected null vectors raise unconditional non-WSS density above 12.03%

## Result and prior scope
For W the Fibonacci Wall–Sun–Sun primes and λ the lower relative natural density of W^c among primes,
 λ ≥ 47382505996031587043458297 / 393864366314060397442908450
   > 1203/10000 = 12.03%.
This replaces the first-order reflected corank contribution in the previous Jan2 WSS reflection dossier (>11.49%, partial-width refinement >11.71%) by a genuine p² determinant contribution. Not a numerical parameter variation, not WSS existence/nonexistence or universal Wall prime-power lift, not a public-open first KPI.

Credit Vitaliy Ogarko, "More than one third of primes are non-Wieferich", arXiv:2612.36233v2, https://arxiv.org/html/2612.36233v2 §6.3 Proposition6.2, for the generic common-null-vector and row+column p² division at base2; previous §4 dyadic, §5 reflection and §7–8 scale ideas are already credited. We adapt the p² reflection to the literal different WSS matrices (1/3,1/5 and complementary 2/5), prove regular residual reflection and parity-specific common arrays with those absolute denominator congruences, handle actual zero square block, and derive the averaged WSS profile. No claim of generic methodological priority. Protected actual WSS definitions/donors and Nishibuchi/Sun/Williams/Matsusaka/Bachmann credits as jan02-wss-dyadic-determinant-density.md and jan02-wss-reflected-determinant-density.md. Current source exact dyadic #2135 and reflection follow-up. Related Ogarko results concern base2 Wieferich, not this WSS density. No RH premise; written proof and exact finite replay, not new native Lean.

## 1. Reused actual square blocks and safe parity widths
Let θ=2/3, legal L multiple3, I={odd 1≤x≤4L/3}∪{even 2≤x≤2L/3}. Both literal WSS matrices K satisfy
 K_xy=2x(D(x,1)−D(y,1))/(y²−x²), x≠y, K_xx=D(x,2),
 D=S_{3,1,0}−S_{5,c,opp}, where (c,opp)=(1,0) original or (2,1) companion, and
 S_{d,c,opp}(x,j)=Σ_{k integer, |dk−c|<dx, k≡x+opp mod2} (d/|dk−c|)^j.
All literal definitions as in prior reflection proof. Let r=2L/(3p)∈[1,41], p large: then p/L∈[2/123,2/3], so p²>10L eventually. All integer clearing weights w_x(p)=1, hence actual A differs locally from p²K by unit row/col diagonal factors. Group indices by squares modp; different square classes have all offdiagonal entries of p²K zero modp (including zero-square/nonzero interactions). Previously verified pole sums ρ_j(x)∈Z_(p) are R_{3,1,0}−R_{5,c,opp} with R defined by eligible positive ℓ satisfying ℓp<dx and ℓp≡±[d(x+opp)−c] mod2d. Then D(x,j)−p^{−j}ρ_j(x)∈Z_(p), because e≤10L<p². For same nonzero square class center a choose signed i with x_i=|a+ip|=σ_i(a+ip), σ_i=1 if i≥0 else−1. Valid centers have a/p strictly below both appropriate cutoff distances and the pole width:
 odd w_o=min(2/5, dist(r,odd), dist(2r,even));
 even w_{e,1}=min(1/5,dist(r,even),dist(2r,odd));
 even w_{e,2}=min(1/3,dist(r,even),dist(2r,odd)), only original p≡±2 or companion p≡±1 mod5, precisely one kernel.
These are the exact prior reflection conditions, not relaxed. Signed index sets invariant under i→−i, contain0, and have no threshold crossings. We now exploit uniformity of their first-order null vectors.

## 2. Common signed offsets and pole arrays; regular reflection mod p
Fix p and one of the matrices and one selected parity ε. Let the group consist of all a>0 of parity ε strictly below p times its valid width; necessarily a<p/2 and center included. For EVERY such a, its entire signed index set is the same
 I_ε={0}∪{±k:k≥1, kp is below cutoff for parity k+ε}.
Indeed valid cutoff distances ensure x_k=kp+a and x_{−k}=kp−a lie on the same side of the cutoff with no equality, exactly the side of kp. It need not be a consecutive set. The pole arrays u_i=ρ_1(x_i), w_i=ρ_2(x_i) are independent of a within this parity group: eligible residue classes depend only on parity k+ε, and the strict valid pole width ensures no eligible cutoff ℓp between d(kp−a) and d(kp+a). Thus evaluating at the formal midpoint cutoff dkp with parity k+ε gives the same list for every center. At i=0 u0=w0=0 by the previous center pole exclusions. Consequently u_i=u_{−i}, w_i=w_{−i} exactly as rationals, shared across centers.

Define h_i=D(x_i,1)−u_i/p, p-integral. We claim h_i≡h_{−i} modp. Indeed each difference of regular boundary sums is supported only on positive denominator integers e in the symmetric interval dkp−da<e<dkp+da, omitting all multiples of p. Endpoints cannot occur because e≡±c mod d, c≠0 mod d, while endpoints divisible by d. The reflection e↦2dkp−e preserves positivity, the interval, the ±[d(x_i+opp)−c] mod2d residue condition (negates residue; x_i parity equals x_{−i}), and preserves exclusion of multiples of p. It pairs reciprocals d/e and d/(2dkp−e) opposite modulo p; any fixed point is dkp divisible by p already omitted. Thus regular difference is zero modulo p for each endpoint separately, and therefore h_i≡h_{−i}. This argument is literal for d3 and d5 including companion opposite parity.

## 3. p² anti-centrosymmetric block and global integral row/column operations
Work over local ring R_p=Z_(p). Start with integral p²K, determinant valuation exactly that of actual A. For each index x prime to p divide its row by 2x (unit in R_p), but for x divisible by p leave its row EXACTLY unchanged. Thus globally defined U remains integral and has same determinant valuation; no nonunit normalization on zero-square block. Within nonzero rows U=p²K/(2x), the symmetric normalized formula. Between distinct square classes, including zero/nonzero, all entries remain zero modp because initial p²K had that property and these are unit row operations.

For each selected center a in one parity group, multiply both row and column x_i by λ_{a,i}=1+ip/(2a)∈R_p^× for every i∈I_ε; leave all other indices including zero square block unchanged. Supports of different centers disjoint, defining global diagonal unit scalings U'. For within-class block U'_a put B_a=2a U'_a, and define rational symmetric H,G:
 H_ij=(u_i−u_j)/(j−i), G_ij=(h_i−h_j)/(j−i) for i≠j;
 H_ii=σ_i w_i, G_ii=0.
H common to group, G may depend on a. All denominators p-units: r≤41 and fixed cutoff |i|≤82, so |j−i|≤164 and p>164 eventually; equivalently p²>10L and actual coordinate sums imply. Verify
 B_a≡H+pG modp².
Offdiag uses x_j²−x_i²=p(j−i)(2a+(i+j)p), hence exact value
 (H_ij+pG_ij) · [2a λ_{a,i} λ_{a,j}/(2a+(i+j)p)].
Last quotient is 1 modp² since numerator differs from denominator by ijp²/(2a) and denominator unit. Diagonal equals (a λ_{a,i}²/x_i) · p²D(x_i,2), where p²D2≡w_i modp² (subtract exact pole part), and aλ²=a+ip+i²p²/(4a), x_i=σ_i(a+ip), giving ratio σ_i modp². Thus diagonal ≡σ_iw_i. With reversal J on I_ε, exact JHJ=−H and JGJ≡−G modp via residual reflection, so JB_aJ≡−B_a modp².

Because |I_ε| odd, +1 eigenspace of J has one more dimension than −1 eigenspace. Exact rational H interchanges eigenspaces, so has a nonzero rational null vector fixed by reversal. Clear denominators and divide by gcd to choose primitive z∈Z^{I_ε} with Jz=z and Hz=0. Primitive means at least one coordinate is p-unit for EVERY prime, even if chosen H depends on p or parity. For every selected center of this group same z satisfies B_a z≡0 modp (shared H). Symmetry of within-class block gives both left and right null, and inter-square entries incl zero block vanish modp, so each copy supported on its own square class pairs with entire global lattice on both sides in p R_p. Also zᵀB_a z≡−zᵀB_a z modp² by J invariance and anti-conjugation, hence zᵀB_a z≡0 modp² (p odd). Since factor2a unit, self-pairing in U' in p² R_p.

For two different selected centers a,b of SAME parity, offsets and pole u arrays identical. Their offblock x_i(a),x_j(b) entries of U' satisfy
 U'_{x_i(a),x_j(b)}≡p(u_i−u_j)/(b²−a²) modp²,
since a,b distinct representatives <p/2 ⇒ square denominator unit, U offdiag p²D1diff/(y²−x²), regular parts vanish at this precision, and row/column λ≡1 modp. Matrix on common offset index i,j is skew-symmetric exactly in displayed modp² formula, so pairing against same z on both sides gives zero modp². We make NO assertion on cross-pairings between different parity groups; this is why we use one parity at a time.

Copies of z across all a in one selected parity have disjoint supports and each has a unit coordinate, so independent modulo p on actual whole lattice. They extend to a basis over R_p, e.g. replace one standard coordinate vector in each disjoint block corresponding to unit coordinate of z, leave all other standard vectors. Change of basis Q has unit determinant. Thus QᵀU'Q has upper-left group block p²-integral (entries in p²R_p), first group rows and cols in pR_p, all other entries integral. Factor p from each of these r_ε rows and then each of their r_ε columns; because group-block entries had p² this leaves an integral matrix. Hence v_p(det A)=v_p(det U')≥2r_ε. This is genuine p² determinant gain, not extra Smith nullity assumption. Repeating for both parity choices gives only max of two lower bounds (not their sum):
 v_p(det A)≥2 max(r_odd,r_even).

## 4. New averaged profile and disjoint prime range
For strict width w∈[0,2/5], count centers of fixed parity a∈(0,pw) is p w/2+O(1), uniform in w. Thus each p in fixed range r∈[1,41], r_odd=p w_o/2+O(1) in both kernels. Even group uses w_{e,2} in precisely one original/companion by p mod5, w_{e,1} in other. Averaging the two proven determinant lower bounds:
 (v_p(det A_orig)+v_p(det A_comp))/2
 ≥ (p/2)[max(w_o,w_{e,1})+max(w_o,w_{e,2})]−O(1).
This REPLACES prior reflected profile (dominates mathematically since 2max≥sum within each matrix); no adding two estimates for same p. Prime range x=p/L∈[2/123,2/3] disjoint from p2 eventually, and prior #2094 h,b identically zero throughout x≤2/3. Omitted exceptional small L/p irrelevant to liminf. PNT on finitely many piecewise continuous profiles gives leading additional quadratic contribution
 C_double=(2/9)∫_1^41 [max(w_o(r),w_{e,1}(r))+max(w_o(r),w_{e,2}(r))] r^{-3} dr,
since x=2/(3r), x/2·|dx|=(2/9)r^{-3}dr. No assumption on WSS distribution or independent residue classes.

Use exact periodic distance segment formulas from partial-width dossier. New max of two clipped affine widths is still piecewise affine on [1,3], with additional crossings. Shift by2 through 20 periods, integrate each exactly using ∫(mr+c)r^{-3}dr = −m/r−c/(2r²). Independent exact replay gives C_double>69041/1000000 (actual ~.0690417412; approximation not used). Same prior θ=2/3, five s_j=(7/32)^j, weights proportional scales, R=79/6, cap221/500 and exact H,F give
 λ ≥ (H+B−G+77/250+69041/1000000)/F
   = 47382505996031587043458297/393864366314060397442908450
   > 1203/10000.
Here B=1/6,G=89/27, dyadic lower77/250 from prime2 exactly as prior proof. No new optimization θ, scales or f.

## 5. Exact replay
jan02-wss-double-reflection-replay.py: reconstructs actual full rational p²K, performs literal row normalization only on p-unit indices, reduces modulo p² checking all denominators units, and verifies 609,100 inter-square zero modulo p checks incl zero-square block. 74 parity-group panels,435 selected actual blocks; common signed offsets/pole arrays, regular reflection,9,203 exact block congruence entries B=H+pG, primitive reversal-even rational nullspace,108,300 global left/right null pairings with ALL lattice indices,3667 actual p² mutual/self-pairings, independent disjoint supports. All exact modular/fraction operations, EXIT0. Finite cases L=60,90,120,180 with primes p²>10L, p≤2L/3. Supplements general proof of integrality and determinant divisibility, not statistical evidence.
jan02-wss-double-reflection-density-replay.py: independent rational direct distance-to-parity crossings, width cap and max crossings,320 shifted affine integration panels, exact C_double lower and stated fraction >12.03%, EXIT0.
Independent proof review and untouched exact replay passed. Structural WSS-specific higher determinant valuation, not new public-open solved KPI.
