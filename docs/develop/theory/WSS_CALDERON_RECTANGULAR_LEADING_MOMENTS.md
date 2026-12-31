# Calderon Problem 6.6: first possible coefficient, higher moment lifting, and complete finite cancellation determination

## Primary statement and prior status

Kevin Calderon, *Ljunggren–Jacobsthal and Bailey-Type Congruences for Rectangular Gaussian Binomial Coefficients*, arXiv:2608.00347v1 (31 July 2026), §6.1, Problem 6.6, printed PDF pp20–21; https://arxiv.org/html/2608.00347v1#S6.SS1. The problem asks to determine the first nonzero term of the adjacent-scale quotient of rectangular coefficients minus one and, where possible, express it via reciprocal moments and Laurent coefficients of the Weierstrass function for the CM lattice.

The exact source ratio is R_ω(A,B;C,D)=∏_{x=A−C+1}^A∏_{y=B−D+1}^B(x+yω) / ∏_{x=1}^C∏_{y=1}^D(x+yω), with A≥C≥1, B≥D≥1 (equation 6.2). The hypotheses of (6.3) are prime p>5, Δ=T²−4N<0, p∤Δ, Legendre(Δ/p)=−1, and ω²−Tω+N=0. Local O=Z_p[ω] is the unramified quadratic DVR with residue F_{p²}.

Existing protected trureturing work (not new): CalderonReciprocalMoments.result, PR #13268/issue #13205 (Conj6.3), CalderonRectangularCongruence.conjecture64 PR #37507 and CalderonBaileyCongruence PR #39795. Exact org PR searches for Calderon and Problem6.6, leading reciprocal coefficient, higher-power, and 6.7 returned no matching PR. Exact arXiv, author/title and leading-term follow-up searches found the primary article and existing protected neighboring resolutions, but no Problem6.6 answer. Original Kalinin Conjecture3 arXiv:2504.07978 was already fully classified by Calderon 2608.00347, expressly excluded from new claims. Priority is bounded, not a worldwide guarantee.

## Main new results

Let P=p^k, U_k={x+yω:1≤x,y≤P, p∤(x,y)}, H_j(k)=∑_{u∈U_k}u^{−j}. Write h=(A−C)+(B−D)ω and g=h+(C−1)+(D−1)ω. Let Q=R_ω(PA,PB;PC,PD)/R_ω(PA/p,PB/p;PC/p,PD/p). All congruences below are in O.

**Moment lifting.** For k≥1, H₂(k)∈p^{2k−1}O, improving the previous p^k bound. For k≥2, with n=p^{k−1},
H₂(k)≡n² H₂(1) mod p^{2k};
H₁(k)≡n² H₁(1)−p n²(n−1)(1+ω)H₂(1)/2 mod p^{2k+1}.
In particular, H₂(k)/p^{2k−1}≡H₂(1)/p mod p, and
H₁(k)/p^{2k}≡Ξ := H₁(1)/p² +(1+ω)H₂(1)/(2p) mod p for all k≥2.

**Explicit first possible coefficient, uniform for every parameter.**
Q−1 ≡ P CD h [ H₁(k)−(P/2)H₂(k)g ] mod p^{4k}.
For k=1, the coefficient of p³ is CD h [H₁(1)/p²−g H₂(1)/(2p)] mod p.
For k≥2, the coefficient of p^{3k} is CD h Ξ mod p.
Whenever these displayed coefficients are nonzero, they are the actual first nonzero p-adic term. The bound p^{3k} is sharp, e.g. p=7, ω=i, A=2,B=C=D=1 for every k≥1. The displayed coefficient is not invariably nonzero; the remaining cases are treated by the complete finite moment method below, rather than mislabelled as exact valuation 3k.

**Complete finite cancellation determination.** Let J=CD(P²−(P/p)²), M=P(A+B(N+1)), e=ceil(log_p M), L=2+Je. For j≥1 define
Δ_j = ∑_{x=0}^{C−1}∑_{y=0}^{D−1} [(h+x+yω)^j−(x+yω)^j].
Evaluate the finite sum
F = ∑_{j=1}^{2L−1} (−1)^{j+1} P^j H_j(k)Δ_j/j  in O modulo p^L.
If F≡0 mod p^L then Q=1 identically. Otherwise set s=v_p(F mod p^L)<L; the actual first nonzero term of Q−1 is p^s·(F/p^s mod p), with a nonzero coefficient in F_{p²}. This is a full terminating determination in terms of literal finite reciprocal moments, including all cancellations. It is not claimed to be a closed CM or low-moment formula in the exceptional cancellation cases; the height-based cutoff is deliberately generous.

**Basis obstruction.** The same CM lattice, with different positive oriented coordinate basis, has different first coefficient: for p=7, k≥2, A=2,B=C=D=1, basis (1,i) yields coefficient 1−i, whereas basis (1,1+i) yields 6+3i in the common physical Gaussian coordinates modulo 7. Both have Δ=−4 and exactly the same lattice Z+iZ, hence identical Weierstrass Laurent coefficients. The leading coefficient cannot be recovered from the CM lattice or its Laurent coefficients alone without the coordinate-rectangle information. This does not rule out a mixed CM-plus-basis expression; no explicit new formula involving Laurent coefficients is asserted.

## Proof of the moment lift

A. Base moments. Reduction U₁→F_{p²}^× is bijective. Every H_j(1) with 1≤j≤5 is in pO, by multiplying residues by a generator of F_{p²}^× (p²−1>5). The stronger H₁(1)∈p²O is supplied by protected Conj6.3. For an independent elementary check: Pair z=x+yω with the representative of −z in the positive square, w=−z+pε, where ε=(1+ω)+1_{x=p}+ω1_{y=p}. Expanding 1/w≡−1/z−pε/z² mod p² and summing gives
2H₁(1)≡−p[(1+ω)H₂(1)+∑_{x=p}z^{−2}+ω∑_{y=p}z^{−2}] mod p².
The two boundary strips modulo p are scalar multiples of ∑_{t=1}^{p−1}t^{−2}=0 mod p (p>3); H₂(1) is already divisible by p. Divide by 2, a unit.

B. Scalar sums. Let n=p^t, t≥1. For j≥0, S_j(n)=∑_{a=0}^{n−1} a^j belongs to p^{t−1}Z, by induction: separate a=u+p^{t−1}v with 0≤u<p^{t−1},0≤v<p and reduce mod p^{t−1}; the sum becomes p S_j(p^{t−1}). For 1≤j≤4 and p>5, multiplication by a primitive residue g∈F_p^× permutes the complete representatives modulo n; g^j−1 is a unit, hence S_j(n)∈nZ. Also S₀(n)=n. Therefore, for W_j(n)=∑_{a,b=0}^{n−1}(a+bω)^j, expansion gives
W_j(n)∈p^{2t−2}O for all j≥0, and W_j(n)∈p^{2t}O for j≤4.
Exactly W₀=n² and W₁=n²(n−1)(1+ω)/2.

C. Lift the complete units. For k≥2, every unit of the positive P×P square is uniquely z+p(a+bω), z∈U₁, 0≤a,b<n=p^{k−1}. Expanding the convergent geometric derivative series in O:
H_r(k)=∑_{j≥0}(−1)^j binom(r+j−1,j) p^j H_{r+j}(1)W_j(n).
The terms tend to zero p-adically, no delicate interchange is required (all sums over z,a,b are finite).
For r=1 the j=0 and j=1 terms are n²H₁(1) and −pW₁H₂(1). For j=2,3,4 base H_{j+1}(1)∈pO and W_j∈p^{2k−2}O, giving v≥2k+1. For j≥5, W_j∈p^{2k−4}O, yielding v≥2k+1 even without a bound on H_{j+1}. Thus the first congruence for H₁ is exact. For r=2, j=0 is n²H₂(1). For j=1,2,3 base H_{j+2}(1)∈pO and W_j∈p^{2k−2}O, giving v≥2k. For j≥4 the weaker W bound suffices. This proves H₂(k)≡n²H₂(1) mod p^{2k}. Divide by the claimed powers and use n−1≡−1 mod p for Ξ. k=1 is base separately.

## Exact block quotient and first coefficient

At scale P, partition numerator and denominator rectangles into CD translated P×P squares, respectively coarse offsets h+x+yω and x+yω for 0≤x<C,0≤y<D. Factors divisible by p are precisely those with both coordinates divisible by p, by inertness. Their total powers of p cancel between rectangles, and their scaled products give the adjacent lower-scale ratio. Thus Q is exactly
∏_{x,y} E(h+x+yω) / E(x+yω),
E(t)=∏_{u∈U_k}(1+P t/u).
This identity is of literal source products, not an assumption about integral lower-scale cancellation. E(t) are units.

For any k, H₃(k)∈P O: multiplication by a fixed unit with residue cube not one permutes the complete residue-unit carrier modulo P, and cancellation of its cube minus one gives zero modulo P (p²−1>3). From the lift and/or prior C6.3, H₁(k)∈P²O, H₂(k)∈P O. Newton identities give e₂=(H₁²−H₂)/2 and e₃=(H₁³−3H₁H₂+2H₃)/6 in P O. Since p>5 the denominators are units. All higher elementary symmetric factors are integral, so
E(t)≡1+P t H₁−P²t²H₂/2 mod P⁴.
Products and reciprocal products of these units combine additively to this precision, since each perturbation is in P³O and all cross products belong to P⁶O. The coarse first and second differences are
Δ₁=CD h,
Δ₂=CD h[h+(C−1)+(D−1)ω]=CD h g,
using sums of ordinary arithmetic progressions. Substituting proves the uniform first coefficient formula. For k≥2, the H₂ term has valuation at least 4k−1≥3k+1; H₁ normalized lift gives Ξ. For k=1 both contribute.

## Exact finite Laurent/logarithmic determination including cancellation

The p-adic logarithm is well-defined on 1+pO since p odd; it is additive on these units. From the exact block quotient and log(1+x)=Σ_{j≥1}(−1)^{j+1}x^j/j we obtain
log Q = Σ_{j≥1}(−1)^{j+1}P^j H_j(k)Δ_j/j.
All H_j and Δ_j are integral. For j≥2L, valuation of each summand is at least k j−v_p(j)≥j/2≥L (if v_p(j)=r≥1, then j≥p^r≥2r; r=0 is immediate). Therefore the finite F above agrees with log Q modulo p^L.

We must prove a priori that this finite precision decides vanishing exactly. Write Q=N_u/D_u for the literal translated unit-factor products after dropping every simultaneously p-divisible coordinate factor. Both are products of J=CD(P²−(P/p)²) Gaussian/quadratic algebraic integers, and D_u is a unit in O. Every factor has complex absolute value ≤P(A+B|ω|)≤M, since |ω|²=N≥1 and |ω|≤N+1. Thus |N_u−D_u|≤2 M^J.
If Z=N_u−D_u is nonzero and s=v_p(Q−1)=v_p(Z), then Z∈p^s O implies its integer coordinates in basis (1,ω) are each divisible by p^s in Z. Consequently Z/p^s∈Z[ω] is a nonzero algebraic integer with positive integral norm; its complex absolute value is at least one. Hence p^s≤|Z|≤2M^J<p^L, so s<L. If Q≠1, then s≥3k by the already proved block congruence. The m≥2 terms in log(1+(Q−1)) have valuation m s−v_p(m)≥s+1, because v_p(m)≤m−2 for p≥3,m≥2. Thus v_p(log Q)=s and log Q/p^s≡(Q−1)/p^s mod p. If F vanishes modulo p^L, the finite bound proves Q=1; otherwise F's first digit is precisely the desired leading digit. No unverified nonvanishing assumption on higher moments is needed.

## Exact replay and evidence boundary

The independent integer-pair script uses literal modular quadratic multiplication (a+bω)(c+dω)=(ac−Nbd)+(ad+bc+Tbd)ω. It recomputes full source ratios by stripping rational p factors individually, independently of the block derivation, checks moment lift at all tested scales, checks uniform coefficient modulo p^{4k}, and directly computes exact unit products in finite cancellation tests. It also evaluates the full bounded logarithmic moment sum and compares first digits to exact product differences. Results: 17 moment lifts, 80 independent source quotient controls, 51 sharp first terms, 12 nontrivial cancellation controls. Five complete bounded-log tests include identity Q=1, generic valuation3, cancellation valuation4 (p7, ω=i, A=8,B=C=D=1,k1), and both same-lattice basis examples. For p7 k2, A2 B=C=D=1, actual leading normalized coefficients are (1,6) in [1,i] and (3,3) in [1,1+i], physical (6,3) in [1,i]. Python untouched EXIT0, RESULT PASS 5.

Claim scope: exact first possible coefficient universally, explicit all-parameter finite leading digit determination in reciprocal moments, sharpness, and obstruction to CM-lattice-only formula. Do not assert a uniform valuation 3k, an explicit mixed Weierstrass Laurent-coefficient expansion, or a new solution of already settled C6.3–6.5. Whether to count Problem6.6 as full settlement depends on interpreting its “whenever possible” CM expression clause; the exact finite leading-term determination is complete, but the stronger mixed Laurent expression is not supplied.
