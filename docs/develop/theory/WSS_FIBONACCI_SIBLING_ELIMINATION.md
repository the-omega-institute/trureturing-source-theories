# Exact Fibonacci evaluation eliminates the next signed sibling layer in the conditional normality test

Preregistered dec30-wss-fibonacci-sibling-elimination-prereg.md. Extends actual source-theories #1645 signed sibling criterion, actual #1635/#1636 finite radical and intersection theorem, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md §§17.1–3 (original golden L_p(1) identity and exact signed mod5 measure), §§18–19,39 (ordinary cyclic multiplier), §44.3 low residual readout. This is not a new conductor census or a claim of actual golden exception. The new point is eliminating the next wild cyclic signed row entirely by an exact normalization of the same row and fixed Fibonacci integer; independently a direct symbolic CRT lift derivation verifies the signs.

## Actual setting and exact result

Use p odd ≠5, actual D=1, λ=(p−1)p^s, s≥2, h=p^s, N=ph, M=pN=p^(s+2), u=1+p. Assume exact contact r=1, P=Φ_N(1+T)+p²B with B(0) unit, and actual maximal abelian conductor a=s. From #1645 the actual same resonant size-N signed row gives either an obstruction (no possible b) or one b∈Fp and a required scalar q_req=η/c∈Fp. Let F_N(Y)=Σ_(a<N) C_a Y^a be the ACTUAL ordinary finite cyclic multiplier representing f(Y−1) mod Y^N−1; C_a are literal Teich-weighted mod5 signed masses. Retain the C_a to precision pM, rather than only p³ as in the low window.

Then the missing actual next scalar q=f_N mod p is exactly
  **q ≡ (L_p(1,χ5)−F_N(u))/M mod p.**
The numerator is divisible by M in Z_p, and the quotient mod p is determined by actual F_N(u) and L_p(1) residues modulo pM. In terms of the fixed integer G=F_(p−χ), χ=(5/p), the analytic value is the exact formula of §17.1,
  J_p = (χ G/p) Σ_(j≥0) (-1)^j binom(2j,j) 5^j G^(2j)/(16^j(2j+1)).
Truncate j=0,...,s+2 for precision p^(s+3)=pM; each rational term is evaluated p-integrally (cancel its p-power denominator before inversion). Thus actual L is Galois iff #1645 lower quotient test finds a b and
  **J_p−F_N(u) ≡ M q_req mod pM.**
This replaces the whole next finer signed row with one exact arithmetic normalization of the SAME resonant row and the classical original Fibonacci integer. It uses higher precision of the coarse row, not the lower-window data alone, and does not infer a=s from it.

## 1. Formal evaluation identity, independent of a radical theorem

Put Ω_N(T)=(1+T)^N−1. Actual ordinary signed control gives f(T)=F_N(1+T)+Ω_N(T) g(T) with g integral p-adic power series, because the finite cyclic quotient represents f and Ω_N is monic distinguished. Reduction modulo p yields Ω_N=T^N. F_N(1+T) has degree<N, hence f_N≡g(0) mod p; since g integral, g(p)≡g(0) mod p. Evaluate at T=p. All substitutions converge in Z_p; by §17 actual f(p)=A(u/(1+p)−1)=A(0)=L_p(1,χ5), with the specified Kubota–Leopoldt normalization. Consequently the difference equals (u^N−1) g(p).

For p odd, u^(p^k)≡1+p^(k+1) mod p^(k+2) by induction using binomial expansion (the other terms have strictly greater grades). Thus u^N−1 ≡M mod pM with exact valuation s+2. The quotient by M in the displayed formula is a well-defined p-adic integer; its residue equals g(p) and therefore q. Different representatives F_N modulo pM give the same residue. If one knows the difference only mod pM, dividing the known multiple of M gives a unique residue modp. No nonlinear approximation or dropping a denominator term is involved. The exact normalized Fibonacci asinh formula and truncation bound from §17.1 (d=v_p G≥1, term valuations≥j) give J_p mod p^(s+3) with j≤s+2. This is an arithmetic identity on the fixed original Fibonacci value, not a search for exceptional primes.

The precision separation is explicit: low data in #1645 still need F_N modulo p³ for E/p² modp and modulo p for U_0..U_(h−1); the additional evaluated F_N(u) needs its actual C_a modulo p^(s+3). These coefficients are exact signed Teich sums at that precision. The term J_p requires the same precision (its initial factor G/p is integral); the arbitrary next-layer coefficient is gone. The combined iff is only for the actual conditional branch with known a=s.

## 2. Direct symbolic CRT and mod5 lift computation

Let m=M mod5, r0=p mod5∈{1,2,3,4}. Write w_m(b) for the signed table of §17.2. Each row vanishes in total over the five residue classes and has one +1 and one −1. For a coarse cell indexed 0≤a<N and 0≤t<p−1, let x_0 be the canonical lift [τ^t u^(−a)]_(pM) where τ is the chosen Teich primitive root, b=[x_0]_M, and k_0=(x_0−b)/M∈{0,...,p−1}. The fine sibling j has exponent a+jN with the SAME t. Since u^(−N)≡1−M mod pM, its representative is exactly
  b_j=b+M[k_0−jb]_p.
Here [.]_p is the least residue in 0,...,p−1. Multiplication by b modp permutes the lift indices because p∤b. The actual fine signed weight at b+M k is W(k)=w_(p m)(b+m k), depending only on the residue classes mod5. The exact signed CRT refinement gives Σ_(k=0)^(p−1) W(k)=w_m(b). Changing j to k in the weighted moment gives in Fp
  Σ_j j W([k_0−jb]_p) = b^(-1)[k_0 w_m(b)−S(b,m,p)],
where S(b,m,p)=Σ_(k=0)^(p−1) k W(k). The actual Teich factor in C_(a+jN) is τ^(−t)≡b^(-1) mod p (because u≡1). Thus summing the genuine sibling moment of #1645 over all coarse cells yields the exact symbolic formula
  **q = Σ_(a<N,t<p−1) b^(-2)[k_0 w_m(b)−S(b,m,p)] in Fp.**
In particular there is no sign change from the ordinary coordinate u^(−a): its negative exponent is exactly what produces k_0−jb.

The residual weighted sum S has a literal five-position formula, independent of p-length enumeration. Put T_5=Σ_(k=0)^4 k W(k), R_0=Σ_(k=0)^(r0−1) k W(k). Write p=5v+r0. Full five-blocks contribute v T_5 because each block's unweighted sum vanishes. The remaining r0 entries contribute 5v w_m(b)+R_0, since refinement and full-block cancellation give Σ_(k<r0)W(k)=w_m(b). Therefore
  S≡−(r0/5) T_5−r0 w_m(b)+R_0 mod p.
All divisions here are by 5, a unit (p≠5). T_5 is simply the index of the +1 minus the index of −1 in the shifted row W, and R_0 is the same truncated difference. This is a finite mod5 identity rather than a growing sum or a prime search.

For an independent check, expand reciprocal lifts:
  1/(b+M k)≡1/b−M k/b² mod pM.
The exact signed harmonic moment H_(pM) of §17.2 gives L_p(1) mod pM by summing fine weights times reciprocal. Meanwhile the coarse evaluation F_N(u) is literally Σ_(a,t) w_m(b)(τ^t u^(−a))^(-1), so modulo pM it uses the canonical lift b+M k_0 in each coarse cell. The difference of these two evaluations is
  H_(pM)−F_N(u) ≡ M Σ_(a,t) b^(-2)[k_0 w_m(b)−S] mod pM,
because their constant reciprocal terms cancel exactly by refinement. This reproduces the quotient, orientation and precision of §1 directly from the genuine mod5/Teich orbit. The direct calculation is valid for every fixed allowed odd p, s at this precision; using it for normality additionally requires the specified conditional golden r1,a=s hypotheses and the prior lower radical criterion.

No claim of authentic exceptional branch occurrence, probability, or any implication from RH. This result is a stricter finite evaluation relation within the actual analytic/class field framework, not an unconditional prime exclusion.

Exact authored replay uses fixed (p,s)=(3,2),(3,3),(7,2),(11,2), actual Teich lifts and each literal fine representative modulo pM, direct extended-Euclidean reciprocal values, symbolic five-position weighted formula, independent full harmonic sum, and exact BigInt original Fibonacci/asinh rational terms with p-denominator cancellation. Hosted V8 PASS 4 panels, 161,464 actual affine CRT lift checks, 15,584 local weighted identities and 15,584 closed mod5 formulas, 161,464 independent harmonic rows, 15,584 coarse lifted rows, and all four exact normalized q/Fibonacci equalities. No exceptional-prime search or actual golden branch occurrence. Independent review pending.
