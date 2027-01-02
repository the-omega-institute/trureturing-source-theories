# Complete standard-seed ratio-density classification in every equal-Newton-slope sector, arbitrary recurrence order

## Theorems and boundary

Let k≥2, let integer a_1,...,a_k have a_k≠0, and define
 x_0=...=x_{k−2}=0, x_{k−1}=1,
 x_n=a_1 x_{n−1}+...+a_k x_{n−k} (n≥k).
 Let P(X)=X^k−a_1X^{k−1}−...−a_k be its characteristic polynomial, and C its forward companion matrix. The ratio set uses all pairs x_n/x_m with denominator nonzero, independently indexed.

**Theorem A.** For every prime p for which all k characteristic roots in the algebraic closure of Q_p have the same valuation, including rational positive common slope, the ratio set is dense in Q_p iff C has infinite order modulo scalar matrices (equivalently no positive power of C is scalar). In particular this is a complete iff for EVERY p∤a_k, all k, with no Pisot, irreducibility, split, separability, or a_k=1 condition; p=2 included. It also classifies every bad prime with a single Newton slope, including repeated roots and fractional slopes. The test is effective by exact integer arithmetic: the equal-slope test is k v_p(c_i)≥(k−i)v_p(c_0) for every coefficient c_i of P, and projective finiteness can be checked by one integer matrix power C^N, N=lcm(1,...,2k^4).

**Theorem B.** If the characteristic polynomial has exactly one root (counted with multiplicity) of strictly smallest p-adic valuation, the ratio set is NOT dense in Q_p. This holds regardless of differences among the larger slopes and also for repeated roots of larger slope.

The general mixed-slope case with multiple smallest-valuation roots, and arbitrary initial seeds of order≥3, remain outside these claims. Entire Sanna Question 1.3 is not claimed solved. This is a complete broad standard-seed equal-slope sector, and unique-minimal-slope obstruction; not a repeat of order-two arbitrary-seed and Lucas first-/second-kind all-prime classifications.

## Primary and protected prior

Sanna 2017, Bull. Aust. Math. Soc. 96, 24–29, Q1.3, as exactly reproduced in Antony–Barman 2023, https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/boldsymbol-padic-quotient-sets-linear-recurrence-sequences/94EA9521B5EF01DBA33341279900542B Question1.1, asks classification for arbitrary order and integer initial data. Sanna Thm1.2 proves all primes for k-generalized Fibonacci. Antony–Barman 2023 Thm1.3 is precisely standard seed, a_k=1, a signed Pisot characteristic root and irreducibility over Q_p; proof uses p-adic logarithm independence. Their 2024/Canadian Mathematical Bulletin follow-up https://arxiv.org/html/2408.06949v1 Thm1.2 treats distinct coprime rational integer roots and x0=0, p∤product; Thm1.3 standard seed with exactly two equal integer roots, distinct other roots and pairwise distinct residues; Thm1.4 standard seed characteristic (X−a)^k, p∤a; Thm1.6 selected arbitrary-seed third-order cases. Their Theorem2.2 cites prior simple-zero sufficiency [20, Cor1.3]. Our new cyclic companion simple-zero argument removes all characteristic-root shape requirements in the standard-seed good-prime sector, and normalization + fixed-gap ratio chart adds all equal slopes including p|a_k.

Protected core search (organization index source theories commit 1dc9a0f6aac8269d8bc104549920416e618b450f, trureturing d4600bb0cecc55cc905526d030b88ea3dcf2c9d8) for Sanna quotient density/standard seed/companion log/Pisot gave no matching general theorem; earlier WSS_REPEATED_ROOT_QUOTIENT_DENSITY.md, WSS first-kind all-prime #2164 and order-two arbitrary-seed related source credited. The existing generalized Fibonacci density theorem is credited to Sanna, and the prior #2164 covers k=2 by a separate direct proof. Search current public papers for arbitrary-order standard initial zeros and projective-order criterion returned Antony–Barman 2023 and 2024 special cases, not this criterion; bounded novelty only, no certainty of historical-first priority or new whole open-question KPI.

## 1. Companion and effective projective obstruction

Use the forward state (x_n,...,x_{n+k−1})^t=C^n v, v=e_k (1-based coordinates), with C rows e_2^t,...,e_k^t,(a_k,a_{k−1},...,a_1). Thus x_n=e_1^t C^n v. For 0≤j<k, e_1^t C^j=e_{j+1}^t. Also C^j v has coordinate k−j equal to 1 and all smaller coordinates zero, by induction, for 0≤j<k. Consequently v is cyclic: v,Cv,...,C^{k−1}v form a basis, determinant ±1. Characteristic and minimal polynomial both P.

If C^M=cI for some M>0, c∈Z\{0} (C is integral invertible over Q). Then for every n≥0, x_{n+M}=c x_n. All nonzero ratios are in the finite union of geometric progressions (x_r/x_s)c^Z for 0≤r,s<M with both terms nonzero. If v_p(c)=0, all such ratios have finitely many possible valuations, hence nondense. If v_p(c)≠0, at any fixed valuation t each progression has at most one point, so its union cannot be dense in the nonempty p-adic annulus of that valuation. This proves the obstruction without any slope assumption.

For effective check, if C^M=cI, its minimal polynomial divides X^M−c, a squarefree polynomial in characteristic zero. Thus P squarefree, and every root quotient is a root of unity. Conversely if P squarefree and all roots λ_i/λ_1 are roots of unity, raising C to a common multiple of their orders gives a scalar by diagonalization over the algebraic closure, hence scalar over Q. Each quotient lies in an extension of Q generated by two algebraic numbers of degree≤k, so degree≤k². If root of unity has order r, φ(r)≤k²; elementary bound φ(r)≥√(r/2) yields r≤2k^4. (For each odd prime factor ℓ^a of r, φ(ℓ^a)≥ℓ^{a/2}; for 2^a, same except a=1 where the loss is √2.) Thus N=lcm(1,...,2k^4) is an explicit finite exponent covering all possible projective orders. If C has finite projective order then C^N is scalar, and converse tautological. This is an effective exact integer test (not claimed efficient). Newton polygon: let P=Σ c_i X^i with c_k=1,c_0≠0, v_p(0)=∞. Its single-slope condition is precisely all points (i,v_p(c_i)) on or above the straight segment (0,v_p(c_0)) to (k,0). This is the stated valuation inequality; common root valuation s=v_p(c_0)/k≥0. For p∤a_k, all roots integral with sum of valuations zero, so s=0 automatically.

## 2. Exact equal-slope normalization on an invariant lattice

Assume equal slope s≥0 rational. Choose positive integer d so m=ds is an integer, and A=p^{−m} C^d∈GL_k(Q_p). All its eigenvalues are p-adic units, even if C is not semisimple. Hence the coefficients of its monic characteristic polynomial are in Z_p and its constant coefficient is a p-unit: they are symmetric sums/products of p-adically integral units and belong to Q_p. By Cayley–Hamilton A and A^{-1} are integral polynomial combinations on the following full Z_p lattice:
 Λ=Σ_{i=0}^{k−1} A^i Z_p^k.
 It is contained in p^{−M}Z_p^k for some integer M≥0, contains Z_p^k, and is a free rank-k Z_p lattice. Indeed any finitely generated full submodule of a rational p-adic vector space bounded between such lattices is free (PID). The characteristic relation gives AΛ⊆Λ and, because constant coefficient is a unit, A^{-1}Λ⊆Λ, hence AΛ=Λ. Therefore A induces an invertible matrix on finite Λ/p²Λ; choose positive t_0 as any multiple of its finite order. Put
 T=d t_0, M_0=m t_0=sT, B=A^{t_0}=p^{−M_0} C^T.
 Then B=I+E with E∈p² End_{Z_p}(Λ). On that lattice, H=log B=Σ_{r≥1}(-1)^{r+1}E^r/r converges in p² End Λ, and exp(zH) converges for all z∈Z_p, even at p=2, since v_p(r!)≤r/(p−1) and E depth≥2. The usual log-exp inverse identities hold by the ordinary one-variable formal power-series identities evaluated at the single small matrix (all powers commute and converge). In particular exp H=B, exp(tH)=B^t for integer t≥0. These identities are in End_Qp(Qp^k), independent of choice of lattice. H commutes with C because B=p^{−M_0}C^T does and continuous convergent sums preserve commutation.

For j=0,...,k−2 define analytic f_j(z)=e_1^t C^j exp(zH) v∈Q_p on Z_p. Initial f_j(0)=x_j=0. For nonnegative integer t, ordinary recurrence relation gives
 x_{j+Tt}=p^{M_0 t} f_j(t).
 This identity uses the raw terms and exact integer exponent M_0, not normalized terms substituted as if raw.

## 3. At least one simple zero via cyclicity

Assume projective order infinite. If all f'_j(0)=e_1^t C^j H v=0 for j<k−1, the first k−1 coordinates of Hv are zero by forward companion orientation. So Hv=γv for some γ∈Q_p. Commutation gives H C^j v=γ C^j v for all j; cyclicity forces H=γ I. Then B=exp H=(exp γ)I, hence C^T=p^{M_0}B scalar, contradiction. Therefore for some j<k−1, f=f_j has a simple zero at0 and is nonconstant. This proof neither assumes distinct roots nor invokes logarithmic independence of algebraic numbers. It is the new bridge from recurrence companion cyclicity to density: among the actual k−1 consecutive known zeros, at least one yields a simple p-adic interpolation zero.

## 4. Exact local image and fixed-gap chart for bad primes

Write f(z)=c z+Σ_{n≥2} c_n z^n, c≠0, converging on Z_p. After a sufficiently deep integer N≥0, normalized
 g(z)=f(p^N z)/(c p^N)=z+Σ_{n≥2} b_n z^n
 has every b_n∈pZ_p and b_n→0. Indeed valuations of c_n are bounded below and v(c_n/c)+(n−1)N uniformly≥1 for n≥2 with N large. Then for z∈Z_p, g(z)≡z mod p, g'(z)≡1 modp, and g(z)=0 iff z=0 (factor z, remaining factor a unit). Moreover each y∈Z_p has a unique preimage under g, by the standard simple Hensel digit induction, starting at z≡y modp; thus f(p^NZ_p)=cp^NZ_p.

If M_0=0 (all roots units), the closure of actual x_{j+Tt}=f(t), t≥0, contains the ball cp^NZ_p since nonnegative integers are dense in Z_p and f continuous. Its ratios with nonzero denominator cover Q_p: choose nonzero b in the ball deep enough that both b and rb lie in it for any r∈Q_p. Approximate independently by actual values, eventually denominators nonzero. This proves good-prime case.

If M_0>0, the varying p^{M_0 t} cannot be discarded. Instead take any target r∈Q_p^×. Choose a positive integer h=p^N h' divisible by p^N with M_0 h>v_p(r). Put β=p^{M_0 h}/r∈pZ_p\{0}. The restricted analytic function
 G(z)=β g(z+h')−g(z)
 has integral coefficients tending to0, G(z)≡−z modp, G'(z)≡−1 modp. (Translation by h'∈Z_p preserves restricted analyticity and reduction.) Hence there is z_0∈Z_p satisfying G(z_0)=0 by Hensel, with G derivative a unit. Since h'>0 nonzero in Q_p and g has unique zero0, z_0 and z_0+h' are both nonzero; otherwise β≠0 and G=0 would force both zero. At t_*=p^N z_0 we obtain
 f(t_*+h)/f(t_*)=1/β=r/p^{M_0 h}.
 Choose any sequence of nonnegative integer t_i→t_* in Z_p; t_i+h≥0, and f(t_i) nonzero eventually. The actual literal sequence ratios are
 x_{j+T(t_i+h)}/x_{j+Tt_i}=p^{M_0 h} f(t_i+h)/f(t_i) → r.
 Thus all nonzero r lie in the closure; zero then too (also raw numerator x_0=0). This completes all equal slopes, including nonunit p-divisible a_k with fractional slope normalized by T. The fixed-gap construction explicitly compensates for p^{M_0 t}; a density assertion about normalized values alone would not prove the raw theorem.

## 5. Mixed slope unique-minimal-root obstruction

Suppose exactly one root λ of P counted with multiplicity has smallest p-adic valuation s. The root is simple and fixed by the Galois group of a splitting field over Q_p since valuation invariant; hence λ∈Q_p, s∈Z_{≥0}. For standard seed, generating function Σ x_n z^n=z^{k−1}/(1−a_1 z−...−a_k z^k). Its simple partial fraction at λ gives coefficient c=1/P'(λ)≠0 of λ^n, verified by evaluating (1−λz) times the generating function at z=1/λ. Other characteristic roots may repeat; partial fractions yield polynomial-in-n coefficients multiplying their exponential λ_i^n, as usual from (1−λ_i z)^{-r} series. Their p-adic valuations, in a finite splitting field, are at least n(s+δ)−O(1) for a fixed δ>0, because coefficient polynomials in integer n are p-adically bounded. Thus x_n/(c λ^n)→1 p-adically, and eventually x_n nonzero with v_p(x_n)=v_p(c)+ns exactly.

If s=0, eventually valuations constant, exceptional initial nonzero terms finite, ratios cannot attain all integer valuations. If s>0, fix any integer t. Among large n,m with ratio valuation t, the exact equation s(n−m)=t forces at most one difference h (if nonintegral none). With n,m→∞ and n−m=h the ratios converge to λ^h. When either index is from the finite initial segment, the other index must remain bounded on that fixed valuation shell by the same eventual arithmetic valuation, so there are only finitely many such pairs. Consequently the closure of the ratio set in this clopen valuation shell is contained in a finite set together with at most one convergent sequence and its limit (or none). This is countable and cannot equal the uncountable shell p^t Z_p^×. Hence nondensity.

## 6. Observation-rank sufficient criterion for nonstandard seeds (optional same mechanism)

For a general nonzero initial state v (not necessarily standard seed), restrict the companion C to its rational invariant reachable space W=span_Q{C^n v:n≥0}, dimension r. Its restriction is invertible because C invertible and W finite-dimensional C-invariant. Let ℓ=e_1^t|_W; it is observable on W since the first k forward observations are precisely coordinate evaluations, so no hidden nonzero state has every observation zero. The vector v is cyclic on W by definition. Suppose there are finitely many nonnegative indices j with actual x_j=ℓC^jv=0 whose observation rows ℓ C^j|_W span an (r−1)-dimensional space (intersection of kernels exactly Q v). For any p at which the roots of the minimal recurrence of this reachable space have equal slope, the same proof applies on W⊗Q_p: log normalization commutes with C, and if all these f'_j(0) vanish then Hv is proportional to v, hence H scalar by cyclicity. Thus an infinite projective order of the restriction guarantees at least one simple interpolation zero, yielding dense raw ratios; finite projective order gives the same finite-union geometric nondensity. This is a sufficient structural hypothesis on arbitrary seeds, not an assertion every seed satisfies it. It exposes the exact linear observation-rank reason the standard seed works (its first k−1 zero observations are independent). No new open-problem KPI.

## Evidence scope

Replay below checks literal companion orientation/cyclicity, actual repeated-root and fractional-slope matrices with bad p including2, exact scalar obstructions, explicit finite matrix powers B=p^{−M_0}C^T, simple local derivative evidence and raw fixed-gap modular Hensel lifts without floating arithmetic. It supplements the general analytic proof, not sampled empirical density. No formalized Lean claim or universal mixed-slope/arbitrary-seed classification.
