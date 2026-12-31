# Complementary parity determinant improves the unconditional non-Wall–Sun–Sun lower density

## Statement, source, priority, and precise boundary
Let W be the set of Wall–Sun–Sun primes and let λ=liminf_{x→∞}|W^c∩[0,x]|/π(x). Then
 λ ≥ 22419/457147 > 49/1000.
This improves the lower bound 35507/872136≈0.04071269 of Yuta Nishibuchi, arXiv:2612.24870v2, Theorem 1.1 (24 December 2026), https://arxiv.org/html/2612.24870v2, by more than 20 percent relatively. It is not a proof or disproof of existence of a WSS prime, nor a solution of Wall's universal lifting conjecture. It advances the actual WSS line, not a separate public-problem first-solve KPI.

Credit Nishibuchi's original determinant, the Matsusaka–Bachmann method, and the Sun/Williams Fibonacci-quotient interval identities. Novel step: a second complementary parity determinant swaps the split/inert weights and the denominator budget, so that averaging the two determinant inequalities improves the optimization before minimization. This is not a minor numerical change of Nishibuchi's (θ,R,f) parameters. Original theorem explicitly did not optimize parameters and expected no significant improvement by that alone. Targeted public searches for Nishibuchi, arXiv ID, complementary/split-inert/parity determinant, stronger density 4.9%, alphaXiv, aiXiv, Hexagon found only original v1/v2 and indexed copies, no prior companion. Organization-wide exact ID issue/PR search empty; broader non-WSS/determinant search returned only unrelated detection-depth plan #39202. Prior Dec30 all-depth alternating harmonic criterion is credited and not duplicated. Priority screening is bounded.

Library-first: actual WSS golden-unit lift publication https://www.trureturing.org/research/wall-sun-sun-golden-unit-lift/ identifies GoldenApparition/FibonacciRank/GoldenPrimeSplitting and the recurrence/matrix lift. Local protected source snapshot includes D5/S3/Arith/Primes/GoldenPrimePowerMatrixPeriod.lean, GoldenCubicBlockExponentOne.lean, FibonacciPrimeStepLift.lean; these confirm the project's exact valuation/rank framing, but the determinant theorem is an additive number-theoretic complement, not a consequence of RH or a claim that RH settles WSS. Classical prime number theorem for fixed arithmetic progressions suffices. No unpublished RH release premise is used.

## 1. Companion matrix
Fix rational θ=17/25 (the argument works for 1/2≤θ<1), choose N divisible by denominators so θN,(1−θ)N integers, and put L=Nn, I={positive odd u≤2θL} ∪ {positive even u≤2(1−θ)L}, |I|=L. Let α'=2/5, β=1/3. For ℓ=1,2 define
 S_A(u,ℓ)=Σ_{j∈Z: |j−α'|<u, j≡u+1 (mod2)} |j−α'|^{-ℓ},
 S_B(u,ℓ)=Σ_{j∈Z: |j−β|<u, j≡u (mod2)} |j−β|^{-ℓ},
 D(u,ℓ)=S_B(u,ℓ)−S_A(u,ℓ).
Define the literal rational matrix C indexed by I:
 C_ab = 2a(D(a,1)−D(b,1))/(b²−a²) if a≠b, and D(a,2) if a=b.
The original Nishibuchi matrix instead uses α=1/5 with the same parity as u. The changed α' and opposite parity both matter.

## 2. Nonvanishing for all n, not generic nonvanishing
Normalize Q_ab=C_ab/a to make Q symmetric. For u odd, S_A(u,2) includes j=0 contribution 25/4. The full β-same odd sum is bounded above by
 Σ_{k≥0} [(2k+2/3)^{-2}+(2k+4/3)^{-2}]
 ≤ (9/4+3/4)+(9/16+3/8)=63/16,
using first term plus integral of a decreasing positive function, Σ(2k+b)^{-2}≤b^{-2}+1/(2b). Thus D(u,2)≤−37/16 for odd u.
For u even, S_B contains j=0 contribution 9. The full α'-opposite odd sum is at most
 (25/9+5/6)+(25/49+5/14)<5.
Thus D(u,2)>4 for even u.

At fixed parity, increasing u by 2 adds j=−u,u+2 for S_B, and j=−u−1,u+1 for S_A. Their ℓ=1 increments are 2(u+1)/((u+1)^2−4/9) and 2(u+1)/((u+1)^2−4/25), respectively. Put Δ=4/9−4/25=64/225>0. Consequently
 0<D(u+2,1)−D(u,1)
  =2Δ(u+1)/[((u+1)^2−4/9)((u+1)^2−4/25)]
  < (Δ/2)(1/u²−1/(u+2)²).
Telescoping between distinct same-parity a,b gives |Q_ab|<Δ/(a²b²). The offdiagonal absolute row sum for same parity is ≤2Δ/a², since Σ_{b≥1}1/b²≤2 by first term plus integral. Since 2Δ=128/225<37/16, the odd principal submatrix is strictly negative definite by Gershgorin, and the even principal submatrix strictly positive definite. The Schur complement of the negative odd block in Q is positive definite: subtracting Yᵀ Q_odd^{-1} Y adds positive semidefinite. Thus Q and C are nonsingular for every n.

## 3. Complementary finite-field factorization (the key new arithmetic)
For p≥7, let type 1 mean p≡±1 mod 5 and type 2 mean p≡±2 mod 5. Put
 (l_p,r_p)=(1/3,3/5) for type 1, (1/5,1/3) for type 2,
 T_p=2Z∩(l_p p,r_p p).
Nishibuchi Lemma 2.1 (credit Sun/Williams) says for WSS p both alternating harmonic sums on these intervals vanish modulo p.

Let J_p⊆I consist of u below the following thresholds:
 type 1: odd u <2p/5, even u<p/3;
 type 2: odd u <2p/3, even u<p/5.
These are exactly the original admissible count formulas with the two prime types exchanged.

Verify p-integrality explicitly. In S_A, p dividing |5j−2| gives |5j−2|=s p, with s p≡±2 mod5 and s≡j≡u+1 mod2. Minimum positive s is 2,3 for odd,even u in type 1, and 4,1 for odd,even u in type 2, respectively. In S_B, p dividing |3j−1| has minimum s=2 for odd u, 1 for even u. Since |j−η|<u, these values give the stated J_p bounds. For distinct a,b∈J_p, a±b are p-units: odd-odd sums/differences are even and <2p in magnitude, mixed sums <p, even-even sums <p, and differences nonzero. For m∈T_p, m±u are p-units. If u is odd, m−u nonzero by parity and m+u<p (type 1 upper 3/5+2/5=1; type 2 1/3+2/3=1). If u is even, u<l_p p and m+u<p. All congruences below thus have legal denominators.

Use the original functions E_{u,ℓ}(m)=(m+u)^{-ℓ}+(-1)^ℓ(m−u)^{-ℓ}, O_{u,ℓ}(m)=(m+u)^{-ℓ}−(-1)^ℓ(m−u)^{-ℓ}, with the original identity
 E_{a,1}O_{b,1}=2a(O_{a,1}−O_{b,1})/(b²−a²) if a≠b, =O_{a,2} otherwise.
For each u, let H_u=Σ_{l_pp<k<r_pp, k≡u mod2} 1/k (mod p). Shifting m by ±u in Σ O_{u,ℓ} leaves the interior contribution (1−(-1)^ℓ) times Σ k^{-ℓ} of that parity, and two boundary sums. At an endpoint ηp the boundary sum is
 Σ_{ηp−u<k<ηp+u, k≡u mod2} [k sign(k−ηp)]^{-ℓ}.
The right endpoint has positive sign and the left negative.

For β endpoint p=3Q+ε, ε=±1, Q even, substitute k=Q+ε j. Then k−βp=ε(j−β), k≡j mod2, so the boundary reduces to S_B modulo p, since k≡k−βp modulo p over rational units and sign gives the absolute value. For the other endpoint:
 * type 1, p=5Q+ε with Q even: at 3p/5 substitute k=3Q+ε−ε j. Then k−3p/5=−ε(j−2/5), center 3Q+ε odd. Thus j≡u+1 mod2 and this boundary equals S_A.
 * type 2, p=5Q+2ε with Q odd: at p/5 substitute k=Q+ε j. Then k−p/5=ε(j−2/5), again center Q odd and boundary is S_A.
Therefore with σ=−1 in type 1 and +1 in type 2, for all primes p≥7 and all u∈J_p,
 Σ_{m∈T_p} O_{u,ℓ}(m) ≡ σ D(u,ℓ) + (1−(-1)^ℓ)Σ_{l_pp<k<r_pp, k≡u mod2} k^{-ℓ}.
In particular for ℓ=2 the second term vanishes. For ℓ=1 it is 2H_u. For WSS p the alternating harmonic identity gives H_a=H_b for all parities. Hence comparing with E O yields
 C_ab ≡ σ Σ_{m∈T_p} E_{a,1}(m)O_{b,1}(m) (mod p) for a,b∈J_p.
Thus the reduction of the J_p block has rank ≤|T_p|. The nonvacuous residual version for arbitrary primes is independently replayed, including non-WSS primes where the correction term is not zero.

## 4. Denominator clearing with exactly exchanged budgets
Set M=max(5θ,10(1−θ)); choose N so ML is integer. For p≤sqrt(ML), set w_u(p)=v_p(2 lcm(1,...,ML)). For sqrt(ML)<p≤ML, let w'_u(p)=1 if any S_A or S_B denominator has p-factor, otherwise 0. Use exactly Nishibuchi's outer congruence clearing rule:
 odd u: w_u(p)=1 if p≤max(u+2(1−θ)L,u/2+θL), else w'_u(p);
 even u: w_u(p)=1 if p≤u+2θL, else w'_u(p).
Set L_u=∏_{p≤ML}p^{w_u(p)} and A'_ab=L_a L_b C_ab.

All entries are integers by the following direct adaptation, spelling out what changes. |a±b|≤4θL≤ML. In S_A, j opposite parity to u, so |5j−2|<5u and even when u odd; after division by 2 in that case the magnitude is <5θL≤ML. For even u its magnitude is <10(1−θ)L≤ML. For S_B, same parity j gives the same evenness of |3j−1| when u odd and corresponding smaller bounds. For the off-diagonal factor at any prime, min(v_p(a−b),v_p(a+b))≤v_p(2a) because their sum is 2a, so v_p(2a/(b²−a²))≥−max(v_p(a−b),v_p(a+b)); this includes p=2. Hence small-prime valuations of all constituent denominators are controlled by 2 lcm; multiplying two copies clears ℓ=2 and the offdiagonal factor times ℓ=1. No prime >ML occurs.

For large p, p²>ML, so after removal of any factor 2 each constituent denominator and a±b has p-valuation at most one. The offdiagonal factor 2a/(b²−a²) has valuation at least −1 (if both a−b and a+b divisible by p, a is divisible by p and cancels one). If a≡±b modp, the chosen w_a=w_b=1: for odd-odd the nonzero even multiple has magnitude ≥2p and a+b≤a+2θL and b+2θL; for odd-even it is ≥p and a+b≤a+2(1−θ)L or b+2θL; for even-even the same bound follows from θ≥1/2. Thus the outer rule covers the extra pole even when one of the sums has a p-pole. Otherwise the factor is p-integral, and w'_a,w'_b alone suffice. Diagonal terms cleared by 2w_u. This proves integrality.

The determinant bound is identical to the argument of Nishibuchi Lemma 3.1: entries C_ab have absolute value O(L), so log|det C|≤O(L log L)=o(L²). Small prime contribution to Σ_u log L_u is o(L²) by the PNT (or elementary bound of O(L^{3/2}log L)). For large p, the condition w'_u=0 holds whenever u obeys J_p thresholds proved above. The outer congruence rules are unchanged. Consequently the original functions g_1,g_2 (paper lines 430–432) bound Σ_u w_u/L up to O(1/L) with their prime types EXCHANGED. PNT in the fixed classes mod5 gives the same sum of integrals. With g=g_1+g_2 exactly Theorem 1.2's g, we have
 limsup_n [log|det A'|/L²] ≤ G:=∫_0^M g(x)dx.
No new prime distribution premise is used.
For WSS p, the J_p block after scaling is still rank ≤|T_p| (diagonal multiplication by L_u over F_p cannot increase rank), so v_p(det A')≥L−rank(A' mod p)≥2|J_p|−|T_p|−L. Counting precisely gives ≥L h_2(p/L)−5 in type 1 and ≥L h_1(p/L)−5 in type 2, using h_1,h_2 exactly Theorem 1.2. Nonnegative valuation handles negative raw lower bounds. This proves the companion analogue of (3.3) for any R:
 limsup_n L^{-1} Σ_{p∈W,p≤RL} h_{swapped type}(p/L) log p ≤ G.
The original (3.3) has the opposite assignment, same G. Each is valid along all n. Averaging and using subadditivity of limsup yields
 limsup_n L^{-1} Σ_{p∈W,p≤RL} hbar(p/L) log p ≤ G,
 where hbar=(h_1+h_2)/2, now independent of prime type. This averaging BEFORE min(f,hbar) is the strengthening.

## 5. Density deduction and exact rational bound
For continuous piecewise C¹ nondecreasing f on [0,R], pointwise f·1_{W^c}+hbar·1_W ≥ min(f,hbar). Let Θ_Wc(x)=Σ_{p≤x,p∈Wc}log p; by partial summation and PNT, liminf Θ_Wc(x)/x=λ. Choose a subsequence RL with Θ_Wc(RL)/(RL)→λ, rounding x to the nearest such multiple (O(1) shift contributes O(log x)/x). Abel summation and f'≥0 then give
 limsup L^{-1} Σ_{p∈Wc,p≤RL} f(p/L)log p ≤ λ∫_0^R f.
The PNT gives lim L^{-1}Σ_{p≤RL}min(f,hbar)(p/L)log p =∫ min(f,hbar). Combining with the averaged determinant upper bound proves
 λ∫_0^R f+G ≥ ∫_0^R min(f,hbar).

Take θ=17/25, M=17/5, R=141/10, c=63/100 and f(x)=min(c,max_{0≤t≤x}hbar(t)). The function is continuous, piecewise linear, nonnegative and nondecreasing. Exact fraction integration (replay derives all breakpoints from rational affine max/min) gives
 G=24671/7500, F=∫f=457147/60000>0,
 H=∫min(f,hbar)=219787/60000.
So λ≥(H−G)/F=22419/457147>49/1000, as claimed.

For transparency f has slopes 0,2/5,7/10,8/15,1/5,0 on intervals with endpoints 0,5/4,5/3,48/25,51/25,63/20,141/10; its final value is 63/100. The replay uses rational arithmetic, no decimal estimates and no assumption of existing WSS primes. The analytic density theorem is written, not yet fully formalized in Lean.
