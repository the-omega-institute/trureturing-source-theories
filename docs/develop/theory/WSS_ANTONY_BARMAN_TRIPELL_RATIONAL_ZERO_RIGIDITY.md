# Rational-twisted-zero rigidity for the Tripell and modified Tripell sequences

## Public open problem and outcome

Deepa Antony and Rupam Barman, [On the p-adic valuation of third order linear recurrence sequences](https://arxiv.org/abs/2402.18279v2), [Results in Mathematics 79, article 276 (2024)](https://doi.org/10.1007/s00025-024-02311-3), arXiv v2 October 16, 2024 (journal published November 13), explicitly ask in Remark 3.6 (arXiv PDF p. 14) whether the valuation conjecture can be rescued by allowing rational twisted zeros for their Tripell and modified Tripell sequences, as occurs partially for Tribonacci. Their second question, existence of a favorable prime for every general third-order recurrence, is separate and not answered here.

We answer the rational rescue question completely:

**Theorem.** For b∈{1,2}, let x_n satisfy x₀=0, x₁=1, x₂=2 and x_{n+3}=2x_{n+2}+b x_{n+1}+x_n. The complete set of twisted rational zeros is exactly the set of twisted integral zeros, namely {−1,0}. In particular there is no rational rescue for either sequence at any prime: replacing integral centers in Conjecture 1.1 by rational centers does not enlarge the class of primes for which it holds. Every noninteger p-adic zero center for either sequence is irrational. Thus the negative cases of the source and those in the companion finite-cohort theorem remain negative even with rational centers.

This is an exact global algebraic theorem over every rational numerator and denominator, not a finite search. The published Examples 1.7–1.8 give the exact integral twisted-zero sets {−1,0}; the new proof excludes every noninteger rational candidate using an elementary denominator bound adapted from Bilu et al. and a cyclotomic-compositum Kummer obstruction. This directly resolves the first question of Remark 3.6.

## 1. Algebraic fields and exact finite residue witnesses

Let P_b(X)=X³−2X²−bX−1. It is irreducible over Q (the only possible rational roots ±1 do not vanish). The discriminants are −87 and −83, respectively, so each polynomial has one real root ρ=λ₁ and two nonreal conjugates λ₂, λ₃. Because P_b(2)<0<P_b(3), 2<ρ<3. All three roots are algebraic units; their product is 1, in particular |λ₂|=|λ₃|=ρ⁻¹ᐟ². Write K=Q(ρ) (a real cubic field), L for the splitting field, and c_i=λ_i/P_b′(λ_i). Then x_n=Σ_i c_i λ_i^n for every integer n. The Galois group of L/Q is S₃, and its unique quadratic subfield is Q(√Δ_b), distinct from Q(√−3) since 87/3=29 and 83/3 are not rational squares. In particular ζ₃∉L.

The following exact modular data are sufficient for all power obstructions:
| b | split prime p | three roots mod p | quadratic characters | cube characters x^((p−1)/3) mod p |
|---|---:|---|---|---|
|1|103|44,76,88|102,1,102|46,1,56|
|2|193|94,132,162|192,192,1|1,108,84|

Each triple consists of three distinct simple roots of the actual polynomial modulo p; it lifts to three roots in Q_p by Hensel. Hence L embeds into Q_p. Since Gal(L/Q) is transitive, choose an embedding mapping ρ to any desired listed root. At least one root is a quadratic nonresidue, and at least one a cubic nonresidue, so ρ is neither a square nor a cube in L, and therefore neither in K. Indeed, a power root of an algebraic unit in Q_p must be a p-adic unit, which would force the corresponding residue to be a power. The cube characters are pairwise distinct, showing moreover that **every ratio λ_i/λ_j, i≠j, is not a cube in L**, at any one of the displayed split embeddings. The exact checks are in the standalone replay.

## 2. No proper power of the real root

We supply an elementary argument avoiding reliance on numerical heights. Suppose ρ=γ^m for γ∈K and m≥4. We may assume γ>0 (replace by −γ for even m if necessary). Because ρ>1 and ρ<3<(33/25)^4, we have 1<γ<33/25. The element γ is an algebraic integer and a unit: it satisfies the monic equation T^m−ρ over the ring of algebraic integers, and its inverse satisfies T^m−ρ⁻¹. It has degree 3 because ρ generates K and is a power of γ. Its two other conjugates are complex conjugates of absolute value γ⁻¹ᐟ² (their m-th powers are λ₂ and λ₃); their product is 1/γ.

Write A for the integer trace and B for the integer second elementary symmetric coefficient of γ. We have γ−2/√γ≤A≤γ+2/√γ, so −1<A<4, hence 0≤A≤3. Moreover B=γ(A−γ)+1/γ. Algebraically,
  B−A=(γ−1)(A−γ−1−1/γ).
Since γ+1/γ>2 and A≤3, this is strictly negative. Its lower bound using A≥0 is −γ²+1/γ, which is strictly greater than −1 because
  γ²−1/γ < (33/25)²−25/33 = 20312/20625 < 1.
Thus −1<B−A<0, contradicting integrality. This excludes all m≥4, while §1 excludes m=2,3. **The real root ρ is not a proper power in K.**

## 3. Denominators of twisted rational zeros divide 3

This follows by adapting the Galois/uniqueness argument of Bilu–Luca–Nieuwveld–Ouaknine–Worrell, [Twisted rational zeros of linear recurrence sequences, Proposition 5.2 and Lemma 5.3](https://arxiv.org/pdf/2401.06537), to the present actual roots. We verify the needed nonunit property explicitly.

First P_b′(λ_i)/P_b′(λ_j) is not an algebraic integer unit for any distinct pair i,j. Otherwise a single unit quotient, by S₃ symmetry, makes all three derivative-generated principal ideals in O_L equal. Their common ideal then divides both Σ_i P_b′(λ_i)=4+3b and ∏_i P_b′(λ_i)=−Δ_b (a sign convention for the discriminant is immaterial here). But gcd(7,87)=gcd(10,83)=1, making the ideal the unit ideal. Then the product of derivatives would be an algebraic unit, impossible as it is the rational integer 87 or 83. Therefore c₂/c₃ is not a unit in any algebraic extension: multiplying the derivative quotient by the root-unit ratio does not change this fact, and integrality of an element and inverse in an algebraic extension would imply they are integral in L.

Let a=n/m∈Q in lowest terms, m>0, and suppose a is a twisted rational zero. Choose y₁=ρ^(1/m)>0, y₂ any m-th root of λ₂, y₃=conj(y₂). Then y₁y₂y₃=1 (positive real m-th root of 1). All choices of rational powers are absorbed into roots of unity; normalizing the first twist to 1, the hypothesized relation has the form
  c₁y₁^n + c₂y₂^n η₂ + c₃y₃^n η₃ = 0
with η₂,η₃ roots of unity.

Set γ=c₂y₂^n, and δ=−c₁y₁^n∈R. The ratio γ/conj(γ) is not a root of unity, since y₂/y₃ is an algebraic unit and c₂/c₃ is not. If γη+conj(γ)η′=δ for two roots of unity, conjugation and subtraction show that η must equal conj(η′): otherwise γ/conj(γ)=(conj(η)−η′)/(η−conj(η′))=−conj(η)η′, a root of unity. Then η is a root of the quadratic X²−(δ/γ)X+conj(γ)/γ, whose root product is not a root of unity. Hence at most one of its roots is a root of unity. We conclude that a solution pair (η₂,η₃) is unique and η₂η₃=1. This reproduces exactly the needed elementary uniqueness, no circular TRZ classification.

Now take any σ∈Gal(Qbar/K); it fixes λ₁ and c₁, while permuting λ₂,λ₃. Write σ(y_i)=ξ_{π(i)}y_{π(i)} where π is the corresponding permutation fixing 1 and ξ_i∈μ_m. Applying σ to y₁y₂y₃=1 gives ξ₁ξ₂ξ₃=1. Apply σ to the relation and divide by ξ₁^n. After reordering the last two terms, the new two twists are roots of unity with product (ξ₂ξ₃/ξ₁²)^n (η₂η₃)^σ = ξ₁^(−3n). By uniqueness they must equal the original pair, whose product is 1. Hence ξ₁^(3n)=1. Coprimality of n,m and ξ₁^m=1 give ξ₁³=1.

For every such σ, σ(y₁³)=y₁³, so y₁³∈K. Since y₁^m=ρ∈K, Bézout gives y₁^g∈K for g=gcd(m,3). If m/g>1, then (y₁^g)^(m/g)=ρ expresses ρ as a proper power in K, contradicting §2. Thus m divides 3.

## 4. Cubic radical independence over the entire cyclotomic compositum

It remains to exclude denominator 3. The key new point compared with the Tribonacci case is that the ratios of the present roots are **not** cubes even after adjoining all roots of unity. Denote by Q^ab the maximal abelian extension of Q in Qbar, by E=LQ^ab, and by L₃=L(ζ₃). The field E contains every root of unity. It is Galois over Q, and every element of Gal(E/L) is central in Gal(E/Q): it fixes L, and its restriction to Q^ab commutes with every automorphism of that abelian extension. Equality on L and Q^ab is equality on their compositum. In particular H=Gal(E/L₃) is central.

Suppose r=λ_i/λ_j, i≠j, admitted a cube root w∈E. Put F=L₃(w). It is finite over L₃ and is an intermediate field of E/L₃. Its fixed subgroup Gal(E/F) is contained in central H, hence normal in Gal(E/Q), so F/Q is Galois; Gal(F/L₃) is central in Gal(F/Q). This latter group is either trivial or cyclic order 3: L₃ contains ζ₃, hence the splitting field of T³−r over L₃ is obtained by adjoining any one root.

Since ζ₃∉L, there is an automorphism of L₃ fixing L and sending ζ₃→ζ₃⁻¹, and it extends to σ∈Gal(F/Q). It fixes r, therefore σ(w)=ζ₃^j w for some j. If Gal(F/L₃) were nontrivial, choose τ with τ(w)=ζ₃^k w, k∈{1,2}. Then
  στ(w)=ζ₃^(−k+j)w, whereas τσ(w)=ζ₃^(j+k)w,
contradicting centrality. Thus F=L₃, so w∈L₃. Taking the norm from L₃ to L (degree 2) gives Norm(w)^3=r². Then (r/Norm(w))³=r, exhibiting a cube root in L, contrary to §1. We have proved r∉E³ for every distinct i,j.

Now if m=3, take y_i³=λ_i as before and let F′=E(y₁,y₂,y₃). This is a finite Galois extension of E, because E contains μ₃, with abelian Galois group of exponent dividing 3. Each y_i is an eigenvector for G=Gal(F′/E), with character χ_i:σ↦σ(y_i)/y_i∈μ₃. The three characters are distinct: equality χ_i=χ_j would imply y_i/y_j∈E, whose cube is λ_i/λ_j, just excluded. Because gcd(n,3)=1, the characters χ_i^n remain distinct. Eigenvectors for distinct characters are linearly independent over E. Explicitly, applying the operator Σ_{σ∈G} χ_j(σ)^(−n) σ to any E-linear relation kills the other terms by character orthogonality, retaining |G| times the jth term. Characteristic zero and y_j≠0 then force its coefficient to be zero.

But the proposed twisted relation has all three coefficients c_iη_i∈E and each nonzero. This contradicts that independence. Therefore m=3 is impossible, and every twisted rational zero is an ordinary integer.

Antony–Barman Examples 1.7–1.8 and Theorem 1.5 establish the exact integral twisted-zero set {−1,0} for each sequence. They use the full Skolem Tool determination of integer zeros, and the Bilu lemma for cubic conjugates. Combining their published theorem with the new denominator and Kummer obstructions proves the asserted exact rational set.

## 5. Consequence for rational rescue at every prime

The general Bilu et al. Theorem 1.5 in [arXiv:2401.06537](https://arxiv.org/pdf/2401.06537) establishes that a rational number a which is a p-adic limit of integer indices n_k with ν_p(x_{n_k})→∞ must be a twisted rational zero, at every regular prime. Both actual recurrences have integral coefficients and unit last coefficient 1, making every prime regular in that paper's sense; the theorem does not require discriminant coprimality.

Suppose that we allow rational center a_i in option L of Conjecture 1.1 (with the same compatibility ν_p(a_i−i)≥ν_p(Q)). That compatibility implies a_i∈Z_p; for each precision k one can choose integers n_k≡i mod Q with ν_p(n_k−a_i)≥k by CRT on the prime-to-p factor of Q and compatibility on its p-power part. Choose distinct increasing n_k to avoid the finite exceptions. Then ν_p(x_{n_k})=κ_i+μ_iν_p(n_k−a_i)→∞ because μ_i>0, so a_i is a twisted rational zero by the general theorem. Our exact classification forces a_i∈{0,−1}, hence the purported rational-center formula is already an integral-center formula. Thus allowing rational centers produces no new affirmative primes.

In particular the five negative cases in the companion finite-table proof exhibit noninteger p-adic zero centers; the centers are genuinely irrational by the same theorem, not merely noninteger. This includes the p29/p83 ramified extensions. Likewise any other noninteger center of an analytic recurrence chart is irrational. This fully answers the first question in Remark 3.6, without needing a finite list of all bad primes.

## 6. Prior work and exact certificates

The exact original public question is in the last substantive paragraph of [Antony–Barman v2, Remark 3.6](https://arxiv.org/pdf/2402.18279v2#page=14); the published version's metadata is confirmed by [the publisher](https://link.springer.com/article/10.1007/s00025-024-02311-3), but its full published text is subscription-only so the literal question is cited from the accessible accepted preprint revision. The authors explicitly highlight rational rescue as future work. Bilu et al. [arXiv:2401.06537](https://arxiv.org/abs/2401.06537) establish the general rational-zero theory, Proposition 5.2's denominator argument for Tribonacci, and Theorem 1.10's exact six-element Tribonacci TRZ set. Their result differs essentially here because Tribonacci root ratios actually are cubes in L (Prop. 5.1), whereas ours are not even in LQ^ab. All shared source methods are credited. Targeted searches for Tripell/modified Tripell with rational twisted zeros, arXiv title/ID, and recent work including public registries returned the original question and the general prior theorem but no matching answer for these two sequences. The core organization exact PR searches for Tripell, modified Tripell, Antony Barman and arXiv ID returned no matches; full-tree independent verification is requested. This is bounded novelty screening. No remote writing or kernel verification yet.

The separate BigInt replay verifies the exact polynomial/discriminant and split-residue certificates, quadratic/cubic characters, all-pair ratio noncube checks, and exact inequalities 33^4−3·25^4=14046>0 and 20312<20625. All checks passed. The proof is analytic algebraic, not a numerical extrapolation or a claim that finite residues themselves prove a global statement. The finite certificates discharge the specific algebraic premises; the Galois and independence argument supplies the full unbounded theorem.

For reporting, this explicit Remark 3.6 result is a stronger public question closure than the companion finite prime-table work; count conservatively as one aggregate first-solve candidate in this dossier after independent mathematical and priority audit, not duplicate KPI for the finite table or separate PRs.
