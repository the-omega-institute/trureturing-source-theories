# A 2-adic divided-difference determinant contribution raises unconditional non-WSS density above 10.84%

## Exact result, scope and priority correction
Let W be Wall–Sun–Sun primes p>5, λ=liminf_{X→∞}|W^c∩[0,X]|/π(X). We prove
 λ ≥ 1708330263854712213290977 / 15754574652562415897716338
   > 271/2500 = 10.84%.
This improves protected #2094 >5.58% and the Jan2 WSS-specific finite dilation mixture >6.127%, and is ~2.66 times Nishibuchi's original public >4.07%. New WSS-specific structural input is the even-index 2-adic analytic continuation/derivative relation for BOTH Fibonacci harmonic kernels, yielding an unconditional leading quadratic determinant valuation at 2. It is not a parameter-only optimization. This does not settle existence or nonexistence of WSS primes, nor Wall's universal prime-power lifting conjecture; no new public-open first-solve KPI.

**Priority addendum to Jan2 multiscale manuscript:** broader prior search (base2 non-Wieferich rather than WSS-specific) found Vitaliy Ogarko, "More than one third of primes are non-Wieferich", arXiv:2612.36233v2 (24 Dec 2026), https://arxiv.org/html/2612.36233 . It gives >0.336767575 lower natural density and already uses finite geometric scale dilation combinations in §§7–8 (ratio 1/6 and multiple profiles). Thus the generic multiscale idea is prior; the Jan2 6.127% WSS-specific extension and exact certificate stand, but generic priority must be explicitly credited to Ogarko. His §4 establishes 2-adic determinant factors for the **base2** Bachmann matrix via even power series and divided differences. We adapt that method here to the literal Fibonacci WSS original/complementary kernels, supplying a new boundary denominator identity and coefficient estimates, not claiming invention of the general divided-difference method. Ogarko's paper's public theorem is about base2 non-Wieferich primes, not Fibonacci WSS. Targeted search for WSS 2-adic determinant/decomposition and exact arXiv ID yielded no overlapping application; bounded screen only.

Primary WSS input Nishibuchi arXiv:2612.24870v2, https://arxiv.org/html/2612.24870v2, Thm1.2/Lemmas2.1–2.4,3.1. Credit Sun/Williams alternating Fibonacci quotient, Matsusaka/Bachmann determinant strategy, source #2082 complementary parity determinant, #2094 rank baseline. Protected source files and actual native donor hashes already verified in Jan2 multiscale note: ComplementaryDeterminant.lean fe6624085510943d1c3a7c04786225fcadeb572c; ComplementaryFieldRank.lean 2f985dd0a57ba68b262f92afc311a1df67ab8832; ComplementaryIntervals.lean c0f01d523622b58c37a9e605cb6824268b66f4d7; GoldenPrimePowerMatrixPeriod.lean 5b8e0e0c591fd615e699bf97bb85f92f5ba640b1. Current books ch02-lucas distinguishes existence question. New 2-adic and analytic argument is written proof + exact replay, not native Lean. No RH premise.

## 1. The actual analytic even-index boundary sums
At rational θ∈[1/2,1), let legal L have θL,(1−θ)L integral and use I={odd 1≤u≤2θL} ∪ {even 2≤u≤2(1−θ)L}, |I|=L. E=(1−θ)L is number even indices. For j=1,2, the original D(u,j) is sum of |k−1/3|^{-j} over |k−1/3|<u,k≡u(2), minus analogous 1/5 same-parity boundary. The complementary D is the same 1/3 boundary minus 2/5 boundary with k≡u+1(2). Both literal rational matrices K have offdiag K_ab=2a(D(a,1)−D(b,1))/(b²−a²) and diagonal K_aa=D(a,2). By prior determinant proof both are nonzero determinants for all legal L.

For u=2s, s positive integer, define
 F_{d,c,j}(s)= Σ_{k=1}^s [ (d/(2dk−c))^j + (d/(2dk−(2d−c)))^j ],
with the three pairs (d,c)=(3,1),(5,1),(5,7). This is exact literal boundary transport: same-parity k=2i, i=−s+1,...,s gives the positive and negative absolute denominators 2dk−1,2dk−(2d−1); opposite-parity k=±(2i−1) at 2/5 gives |5k−2|=10i−7 or10i−3. All denominators odd. Consequently D(2s,j)=F_{3,1,j}(s)−F_{5,1,j}(s) (original), or F_{3,1,j}(s)−F_{5,7,j}(s) (companion).

Fix one pair d,c. Let R(k)=d/(2dk−c)+d/(2dk−(2d−c)). For k∈Z₂ it has convergent expansion R(k)=Σ_{h≥0} A_h k^h, where
 A_h=−d(2d)^h [c^{−h−1}+(2d−c)^{−h−1}], v₂(A_h)≥h,
since d,c,2d−c all odd. Use Faulhaber's P_h(s)=Σ_{k=1}^s k^h and the standard Bernoulli convention B_1^+=1/2. Its coefficient of s^j for 1≤j≤h+1 is binom(h,j−1) B^+_{h+1−j}/j; von Staudt–Clausen gives v₂(B^+_k)≥−1, including B0,B1. Thus v₂([s^j] A_h P_h(s))≥h−1−v₂(j)≥h−1−log₂(h+1). The lower bound tends uniformly to infinity, justifying collecting coefficients and analytic convergence on Z₂ of F(s)=Σ_h A_h P_h(s), which interpolates F_{d,c,1}(s) on positive integer s and F(0)=0. Its coefficient of s^j has valuation ≥j−2−v₂(j), since h≥j−1.

The recurrence F(s)−F(s−1)=R(s) holds for all Z₂ by continuity/density; R(1−s)=−R(s) just swaps and negates the two odd denominators. Therefore F(−s)=−Σ_{k=−s+1}^0 R(k)=Σ_{k=1}^s R(k)=F(s) on positive integers, hence even as analytic power series. For example a nonzero odd part would have a lowest nonzero term dominating at sufficiently small s=2^j, contradiction. In particular F'(0)=0. Differentiating the recurrence gives
 F'(s)−F'(s−1)=−2[(d/(2ds−c))²+(d/(2ds−(2d−c)))²].
Summing for s positive yields F'(s)=−2 F_{d,c,2}(s). Termwise differentiation is legitimate since uniform coefficient valuations tend to infinity and multiplying by integer exponents cannot reduce them.

For either D kernel the difference of two such even analytic series is Γ(s²)=Σ_{e≥1}γ_e s^{2e}, with
 D(2s,1)=Γ(s²),    D(2s,2)=−s Γ'(s²),
 v₂(γ_e)≥2e−2−v₂(2e).
Only the lower bound, not the exact coefficient valuation from Ogarko's different base2 kernel, is needed.

## 2. Literal determinant normalization and finite valuation bound
Normalize symmetry via S_ab=K_ab/(2a). Offdiagonal S_ab=(D(a,1)−D(b,1))/(b²−a²), diagonal S_aa=D(a,2)/(2a). Then K=diag(2a) S, so v₂(det K)≥v₂(det S). Also the actual prior integer denominator clearing A=diag(L_a) K diag(L_a) with positive integers L_a gives v₂(det A)≥v₂(det K). No inverse scaling or denominator cost removed.

Put y_a=s² for even a=2s. The even-even block (including diagonal by derivative identity) is
 S_ab=−(1/4) Σ_{i,j≥0} γ_{i+j+1} y_a^i y_b^j.
The mixed block for even a, odd b is expanded via geometric unit denominator:
 S_ab=[Γ(y_a)−D(b,1)]/(b²−4y_a)=Σ_{w≥0} c_{wb} y_a^w,
 c_{wb}=−4^w D(b,1)/b^{2w+2}+Σ_{e=1}^w 4^{w−e}γ_e/b^{2(w−e)+2}.
Both converge on Z₂. Let ℓ=ceil log₂(10L). For odd baseline indices b, each literal denominator |dk−c|<db≤10L gives v₂ D(b,1)≥−ℓ and v₂ D(b,2)≥−2ℓ, with d odd. For odd-odd offdiag the factors b±a have valuation≤ℓ each, hence v₂ S≥−3ℓ; diagonal v₂≥−2ℓ−1≥−3ℓ.

Order even indices first, y_r=r² for r=1,...,E. Apply divided difference order i on first i+1 nodes for row i+1 and the same operation to the corresponding columns, i=0,...,E−1, leaving odd rows/cols unchanged. Let B̃=T S Tᵀ with rational T lower triangular; v₂ det T=−V_E, where V_E=Σ_{s<r≤E}v₂(r²−s²). Thus
 v₂(det S)=2V_E+v₂(det B̃).
An order i divided difference annihilates monomials y^k for k<i and is integer for k≥i, from generating formula D_i[(1−yz)^−1]=z^i/Π_{r≤i+1}(1−y_r z). It applies termwise to convergent series (finite linear combination of evaluations).

For even-even orders i,j, surviving total degree w≥i+j has coefficient −γ_{w+1}/4 of valuation ≥2w−2−log₂(2w+2), which is increasing in w≥0. Since 2(i+j)+2≤4E−2≤2L<10L, after divided differences the valuation ≥2(i+j)−2−ℓ. In mixed entry order i, surviving degree w≥i has coefficient valuation ≥min(2w−ℓ, 2w−2−log₂(2w+2)), by the above formula (if w=0 the sum empty), hence ≥2i−2−ℓ. The odd block stays ≥−3ℓ. In every determinant expansion term, the even row and column order contributions total 4Σ_{i=0}^{E−1}i=2E(E−1), and bounding the loss from every entry by 3ℓ+2 gives the exact finite inequality
 v₂(det S) ≥ 2V_E+2E(E−1)−(3ℓ+2)L.
This remains valid under cancellation by the non-Archimedean triangle inequality. Finally exact product ∏_{s<r}(r²−s²)=(2r−1)!/r gives V_E=Σ_r v₂((2r−1)!/r)=E²−O(E log(2E)) by Legendre's formula, so for both actual matrices
 v₂(det A) ≥ 4(1−θ)² L²−O(L log L).
This is an unconditional contribution from the single prime 2, independent of the WSS status of odd primes. It is the WSS-specific analog of Ogarko's §4, with unequal cutoffs and different literal boundary kernels.

## 3. No double-counting; sharper WSS inequality
Previously #2094 bounded log|det A| above by (G+o(1))L², then counted prime p≥7 valuation contributions (same parity baseline b_i and WSS-only increment h_i−b_i). The two matrices exchange shape assignments by split/inert, so averaging and PNT gives
 limsup_{L legal} (1/L)Σ_{p∈W} q(p/L)log p ≤ G−B
as in Jan2 multiscale note, q=(h1+h2−b1−b2)/2, B=∫ bbar. The prime 2 was not included in those lower prime-valuation sums (small-prime denominator *upper* cost was o(L²), which does not remove actual valuation of K). We now add the disjoint prime 2 lower contribution v₂(det A)log2 to each actual determinant's total valuation. Since this lower bound holds uniformly for legal L and both kernels, after averaging the same PNT subtraction yields
 limsup_{L legal} (1/L)Σ_{p∈W} q(p/L)log p
   ≤ G−B−4(1−θ)² log2.
Full q support x≤15; use prior cutoff 15 for full sums. There is no additional scaling factor in this contribution because matrix dimension is L and E=(1−θ)L as above. Applying finite rational dilates with weights summing1 preserves this entire improved budget (Ogarko prior scale idea and our WSS-specific Jan2 adaptation). For mixed kernel Qmix=Σ w_i q(x/s_i)/s_i and continuous nondecreasing f on [0,R], the same liminf rounding and Abel/PNT argument yields
 λ ≥ [∫_0^R min(f,Qmix)+B−G+4(1−θ)² log2]/∫_0^R f.
Nothing about p=2 is treated as a WSS-prime density contribution.

## 4. Exact rational density certificate above 10.84%
Choose θ=2/3 (legal N=3, M=10/3), five scales s_j=(7/32)^j for j=0,...,4, weights w_j=s_j/Σs_i, cutoff R=79/6, f=min(221/500,running max Qmix). Base T multiples of 3·32^4 give all five L_j=s_jT exact legal multiples of3; nearest such base to a liminf X/R changes endpoints only by a fixed absolute amount independent of X. As in preceding note, no scale independence assumed.

Use log2=2Σ_{j≥0} 1/((2j+1)3^{2j+1}) > sum first four terms >693/1000, exact. Then 4(1−θ)² log2>77/250. Exact piecewise rational arithmetic gives
 G=89/27, B=1/6,
 H=∫min(f,Qmix)=9349587257449726788845537/2708100635659264327680000,
 F=∫f=51485538080269332999073/8850002077317857280000.
Thus (H+B−G+77/250)/F is exact fraction announced above, >271/2500. No numerical optimizer cited as evidence.

## 5. Replay and boundaries
Exact Python determinant replay independently verifies literal original/companion even-boundary transport; analytically derived coefficients using exact Bernoulli/Faulhaber power sums with 72 terms and uniform tail bound (precision at least 56); 186 exact boundary/Taylor checks,219 coefficient lower bounds, 4184 actual divided-difference matrix entry bounds,18 exact determinant valuation relations and finite lower bounds. The separate independent PL certificate constructs primitive breakpoints directly from affine crossings, combined scale knots, running max and min crossings; 441 exact affine checks, 36 mixed knots,46 test/minimum knots,55 legal-size rows, exact total mass preservation and rational log bound. Both EXIT0. These exact finite checks supplement the general analytic proof; they do not estimate WSS prime frequency from samples.

This is a meaningful WSS quantitative advance with actual new determinant valuation input. Not a claim of WSS existence/nonexistence, logarithmic density one, prime count exact asymptotic, or full native Lean proof.

Independent full analytic audit and untouched exact replay PASS using actual protected kernels and primary Nishibuchi/Ogarko sources. No WSS existence or full Lean claim.
