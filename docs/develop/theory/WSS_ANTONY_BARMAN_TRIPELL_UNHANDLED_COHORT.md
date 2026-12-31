# Complete remaining decisions in Antony–Barman's Tripell and modified Tripell prime table (with ramified extensions)

## Exact public source and scope

Deepa Antony and Rupam Barman, [On the p-adic valuation of third order linear recurrence sequences](https://arxiv.org/abs/2402.18279v2), filed February 28, 2024, revised October 16, 2024; [PDF](https://arxiv.org/pdf/2402.18279v2), Conjecture 1.1 p. 2, Examples 1.7–1.8 and Theorem 1.9 pp. 4–5, ask/classify the same piecewise-constant or linearly index-dependent p-adic valuation property for two actual third-order recurrences:
  x₀=0, x₁=1, x₂=2; x_{n+3}=2x_{n+2}+b x_{n+1}+x_n, b=1,2.
The recurrence applies bilaterally on Z because the last coefficient is 1. Here b=1 denotes Tripell and b=2 denotes the modified Tripell.

The exact Conjecture 1.1 is that there exists a positive integer Q such that on each residue class i modulo Q, ν_p(x_n) is either a nonnegative constant or κ_i+μ_iν_p(n−a_i) with a_i,κ_i integers, μ_i positive integer, ν_p(a_i−i)≥ν_p(Q), apart from finitely many integer n per class. This is the source's restatement of Bilu et al. C1.2 for a general third-order recurrence, not a claim of the unrestricted conjecture (already false). Theorem 1.9 classifies primes 5≤p≤1000 except its displayed omissions. Subtracting its twelve affirmative primes from each exception list yields exactly:
- Tripell: 5, 19, 29, 41, 151, 283, 571, 877.
- Modified Tripell: 7, 83, 397.

The paper's local methods explicitly exclude primes dividing the discriminant. The discriminants of X³−2X²−bX−1 are −87 for b=1 and −83 for b=2. Thus p29 and p83 are **ramified, not originally within the formal good-prime hypothesis**. We settle the nine genuinely unhandled good-prime entries and, separately, both ramified entries for the literal Conjecture 1.1 using a matrix interpolation that does not assume unramified splitting.

## Result

The six affirmative decisions, with all integer n (including the zeros 0 and −1 with valuation +∞), are:
  ν_p(x_n)=1+ν_p(n−a) if n≡a (mod Q) for a∈{0,−1}; otherwise ν_p(x_n)=0.
| b | p | Q | scalar s mod p | x_Q/p mod p | x_{Q−1}/p mod p |
|---|---:|---:|---:|---:|---:|
|1|19|24|7|1|6|
|1|151|25|32|108|8|
|1|283|94|238|213|159|
|1|571|190|461|515|184|
|1|877|292|282|239|796|
|2|397|66|34|320|271|

The three remaining good-prime decisions are negative: Tripell at p5 and p41, modified Tripell at p7. The two excluded ramified primes also fail the literal conjecture: Tripell p29 and modified Tripell p83. These statements genuinely classify all eleven omitted entries; they do not claim the full infinite conjecture for all primes, the non-rational center refinement in Remark 3.6, or existence/nonexistence of Wall–Sun–Sun primes.

## 1. Actual companion and bilateral interpolation

Write v=(0,1,2)^T and A_b=((0,1,0),(0,0,1),(1,b,2)); e selects the first coordinate. Then x_n=eA_b^n v for every integer n, since det A_b=1. Its inverse is ((−b,−2,1),(1,0,0),(0,1,0)). In particular x_{−1}=0.

For an odd prime p≥5, any step N with A_b^N≡I mod p, and any integer l, set D=A_b^N−I and define
  f_l(t)=e A_b^l Σ_{j≥0} binom(t,j) D^j v, t∈Z_p.
All matrix coefficients of D^j are divisible by p^j. The polynomial coefficients of binomial(t,j) have p-adic valuation at least −ν_p(j!), and j−ν_p(j!)→∞ by Legendre's formula. Consequently this converges coefficientwise as a restricted power series, agrees with x_{l+Nt} for integer t≥0 by the binomial theorem, and then agrees for all integer t (including negatives) by continuity of the matrix-power interpolation, or directly from the p-adically convergent inverse-binomial expansion. No assumption on the discriminant or ramification is required.

Because p≥5, every j≥2 satisfies j−ν_p(j!)≥2 and every j≥3 satisfies j−ν_p(j!)≥3. Thus, when x_l≡0 mod p,
  f_l(t)/p≡u+dt (mod p), u=x_l/p mod p, d=(x_{l+N}−x_l)/p mod p.
as an identity of restricted power series modulo p. If d≠0 a unique simple root t_* exists in Z_p, by Hensel, with t_*≡−u/d mod p. Also
  f_l(t₁)−f_l(t₂)∈p(t₁−t₂) Z_p.
since the constant coefficient cancels and all nonconstant power-series coefficients are p-divisible.

An integer center lemma is useful even at ramified primes. Suppose f_l(t_*)=0 and a=l+Nt_* happens to be an ordinary integer. Let λ_i be the three roots of P_b(X)=X³−2X²−bX−1 in a p-adic splitting field. They are distinct in characteristic zero and integral units (monic polynomial and constant term −1). By A_b^N≡I mod p and the eigenvector (1,λ_i,λ_i²)^T, λ_i^N−1∈pO. Hence the same binomial interpolation on eigenvalues is valid and
  f_l(t)=Σ_i c_i λ_i^l (λ_i^N)^t, c_i=λ_i/P_b′(λ_i).
For rational t_*=(a−l)/N∈Z_p, the p-adic power obeys ((λ_i^N)^{t_*})^N=(λ_i^N)^{a−l}. This follows by continuity of the multiplicative identity for ordinary integer exponents in the binomial interpolation. Therefore ξ_i=λ_i^l(λ_i^N)^{t_*}/λ_i^a is an Nth root of unity. It follows that Σ_i ξ_i c_i λ_i^a=0, a twisted integral zero (the equality is algebraic and may be transported from the p-adic algebraic closure to the complex algebraic closure). Antony–Barman Examples 1.7–1.8 and Theorem 1.5 explicitly establish that each of the two sequences has exactly the twisted integral zeros {−1,0} (their cited Skolem Tool determines the integer zeros, and Antony–Barman Lemma 2.3 (citing Bilu et al., Lemma 2.5) excludes nontrivial twisting except common phase). Thus **any integer center is −1 or 0**, including centers of the ramified matrix charts. This uses the published zero classification, not a new unverified Skolem computation.

Finally, a root with a=l+Nt_*∉Z disproves Conjecture 1.1: choose arbitrarily large distinct nonnegative integers t_k→t_* p-adically, e.g. a chosen residue modulo p^k plus sufficiently large multiples of p^k. Then n_k=l+Nt_k→a and ν_p(x_{n_k})→∞. In any proposed finite partition into residue classes, one class contains infinitely many n_k. Option C is impossible, and option L implies ν_p(n_k−a_i)→∞ for an ordinary integer a_i, contradicting uniqueness of the Q_p limit since a∉Z. The finite exceptional n do not affect this argument.

## 2. Six affirmative cases via projective periods, not an assumption of pure matrix period

The table in the result gives the exact matrix identity A_b^Q=s I mod p, checked by ordinary finite modular multiplication; s is a nonzero residue, so choose its integer representative and set B=s^{-1}A_b^Q over Z_p. Then B=I+E with E∈pM_3(Z_p). For integer a=0 or −1 and t∈Z, x_{a+Qt}=s^t e A_b^a B^t v; multiplication by the unit s^t does not affect valuation. Both anchor values are zero. For the first nonconstant term,
  e A_b^a E v=s⁻¹ x_{a+Q}.
has exact p-adic valuation 1 by the explicit slope columns. For j≥2, the numerator of binomial(t,j) contains t, so ν_p(binom(t,j))≥ν_p(t)−ν_p(j!) (also for negative integers t), and hence
  ν_p(e A_b^a E^j v binom(t,j))≥j−ν_p(j!)+ν_p(t)>1+ν_p(t).
The first term strictly dominates every other term. Therefore ν_p(x_{a+Qt})=1+ν_p(t)=1+ν_p(n−a), since p∤Q. For all other residues l modulo Q the direct recurrence modulo p gives x_l≠0, and projective shift multiplies it by s^t, proving the zero valuation exactly. The finite coefficient checks and recurrence residues are exhaustive over 0≤l<Q and explained in the accompanying replay. This establishes the full positive formulas for arbitrary depth, not just a finite check or a literal period misidentified as a projective one.

## 3. Five negative decisions

The following exact matrix-chart witnesses have A_b^N=I mod p, as verified by direct modular matrix multiplication.

| b | p | N | l | u=x_l/p mod p | d=(x_{l+N}−x_l)/p mod p | center a mod p |
|---|---:|---:|---:|---:|---:|---:|
|1|5|24|3|1|1|4|
|1|29|406|46|25|15|17|
|2|7|57|7|6|6|6|
|2|83|6806|51|16|66|51|

Each row gives a unique simple root of the normalized linear reduction in §1 (d nonzero). In the p29 and p83 rows, p divides N but this causes no problem: a=l+Nt_* is congruent to l modulo p, with residue neither 0 nor −1. By the integer center lemma these centers are not ordinary integers. In the p5 and p7 cases a≡−1 mod p, so one further exact residue excludes that possibility:
- Tripell p5: n=99=3+24·4, n+1=100≡0 mod 25, and x_99≡100 mod 125. If a=−1, then t_*=(−1−3)/24≡4 mod25; the Lipschitz congruence in §1 would imply x_99≡0 mod125, a contradiction.
- Modified Tripell p7: n=2743=7+57·48, n+1=2744≡0 mod49, and x_2743≡147 mod343. If a=−1, then t_*=(−1−7)/57≡48 mod49; the same Lipschitz argument would imply x_2743≡0 mod343. Also a≠0 by the residue already obtained. Therefore neither center is an integer.

Tripell p41 is genuinely quadratic, not a simple first-order branch. Set N=40,l=−1. Here A_b^N=I mod41 and x_l=0. Direct computation modulo p³=68,921 gives x_{39}=11,767=7·41² and x_{79}=57,154=34·41²; therefore Δx_l/p²≡7 and Δ²x_l/p²≡20 modulo41. The bound on coefficients j≥3 from §1 proves
  f_{−1}(t)/41²≡7t+20 binom(t,2)=10t²−3t (mod 41).
Its two simple roots modulo41 are t=0 and t=29. The latter lifts uniquely, yielding a=−1+40t_*≡11 mod41, distinct from both possible integral twisted zeros. This is a second p-adic zero, not the ordinary zero at −1; the center lemma and finite-partition argument yield the required negative decision.

## 4. Prior work and exact replay

The 2024 primary source (Theorem 1.9) explicitly omits all these cases from its proved conclusions. The 2020 Bravo–Díaz–Ramírez paper [The 2-adic and 3-adic valuation of the Tripell sequence and an application](https://doi.org/10.3906/mat-1907-40) (see source reference [4], Turkish J. Math. 44 (2020), 131–141) concerns p2 and p3, not the present p≥5 entries. Bilu et al., [Twisted rational zeros of linear recurrence sequences](https://arxiv.org/abs/2401.06537), studies general finite TRZ sets and exact Tribonacci TRZs, not this Tripell cohort. Antony–Barman's own Example 1.7/1.8 published integral twisted-zero classification is used and credited; the new contributions are the nine remaining good-prime decisions and the two separately ramified extensions, using actual projective recurrences and quadratic interpolation. Targeted search of arXiv ID, paper title + Tripell / modified Tripell + individual primes, twisted-zero articles, and indexed recent registries (Hexagon, aiXiv, LeftToSolve) did not reveal a later matching cohort closure. The core organization exact PR scans for Tripell, modified Tripell, Antony Barman and arXiv ID returned no hits; full-tree corroboration requested separately. This is a bounded novelty check, not an absolute guarantee of worldwide priority.

The exact accompanying replay uses BigInt only, actual matrix exponentiation and independent forward recurrence, exhaustive projective residue panels, exact first/second differences, actual negative indices via the inverse matrix, and five Hensel digits per counterexample. It asserts exact cohort equality with the two literal source exception-minus-positive lists. Results: 8,013 minimal matrix/projective order position checks; 6,975 signed-depth and nonzero-residue checks; twenty unique Hensel digit lifts; six mod-p root checks (one quadratic branch has two); all passed. Positive six, negative five. No numerical approximation, no native proof claimed. The underlying all-depth statements are proved analytically above; finite checks only certify the displayed finite arithmetic. Count at most one aggregate finite open-region closure after independent review, not eleven independent global conjectures; the two discriminant-excluded extensions are credited distinctly.
