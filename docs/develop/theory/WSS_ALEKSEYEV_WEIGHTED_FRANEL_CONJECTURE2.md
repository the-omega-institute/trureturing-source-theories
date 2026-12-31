# Alekseyev–Amdeberhan–Shallit–Vukusic Conjecture 2: full proof and stronger integral Franel-polynomial valuation

## Primary public problem, exact domain, scope
Max A. Alekseyev, Tewodros Amdeberhan, Jeffrey Shallit, Ingrid Vukusic, [On the p-adic valuations of values of Legendre polynomials](https://arxiv.org/abs/2505.08935), arXiv:2505.08935v1, 13 May 2025. In the full paper [§2, p4, Conjecture 2](https://arxiv.org/pdf/2505.08935#page=4), the authors ask for the ternary valuation of the literal sum A(n)=Σ_{k=0}^n binom(n,k)^3 2^k for every integer n≥0. Their asserted formula is s₃((n−1)/2)+1 when n≡−1 mod 6, and s₃(floor((n+1)/2)) otherwise, where s₃ is ternary digit sum. This is independently posed and distinct from the paper's already solved Legendre / squared-binomial identities, which are not counted here. The result below proves this exact conjecture for every n without numerical assumptions and also gives a one-parameter extension.

More generally define F_n(z)=Σ_{k=0}^n binom(n,k)^3 z^k over Z[z]. Let n=2m+δ with m≥0 and δ∈{0,1}. For every integer z such that z≡−1 mod 3 and z≠−1, the exact formula is
  ν₃(F_n(z)) = s₃(m) + δ ν₃(1+z).
At z=−1, F_{2m}(−1)=(-1)^m (3m)!/(m!)³ and F_{2m+1}(−1)=0, the classical Dixon evaluation. This exceptional point is not asserted to have finite valuation in the odd case.

## 1. Elementary exact polynomial expansion
We establish the polynomial identity
  F_n(z) = Σ_{j=0}^{floor(n/2)} Γ(n,j) z^j (1+z)^{n−2j},
  Γ(n,j) = (n+j)! / [(j!)³ (n−2j)!].
The Γ are integers, because the denominator parts j,j,j,n−2j sum to n+j, and the quotient is a multinomial coefficient. All exponents and factorial arguments are nonnegative.

For each 0≤k≤n, let l=n−k. The coefficient of z^k on the right is
  Σ_{j=0}^{min(k,l)} (n+j)! / [(j!)³ (k−j)! (l−j)!]
  = binom(n,k) Σ_j binom(k,j) binom(l,j) binom(n+j,j).
We prove the inner sum equals binom(n,k)², using only the elementary Vandermonde convolution. All sums can be taken over nonnegative indices with binom(a,b)=0 when b>a. First,
  binom(n+j,j) = Σ_{i=0}^j binom(n,i) binom(j,i)
by Vandermonde, as binom(j,i)=binom(j,j−i). Exchange the finite sums and use
  binom(k,j)binom(j,i) = binom(k,i)binom(k−i,j−i), 0≤i≤j≤k.
For fixed i≤min(k,l), put r=j−i. Then the sum over j of binom(k−i,j−i)binom(l,j) equals
  Σ_r binom(k−i,r)binom(l,l−i−r) = binom(k−i+l,l−i) = binom(n−i,l−i),
where effective r range is nonnegative and ≤min(k−i,l−i). Hence the inner sum becomes
  Σ_i binom(n,i)binom(k,i)binom(n−i,l−i)
  = binom(n,l) Σ_i binom(k,i)binom(l,i)
  = binom(n,l) binom(n,k)
  = binom(n,k)².
Here the second equality uses binom(n,i)binom(n−i,l−i)=binom(n,l)binom(l,i), and the next equality again is Vandermonde (binom(l,i)=binom(l,l−i), giving binom(k+l,l)=binom(n,l)=binom(n,k)). Thus the displayed coefficient is binom(n,k)^3, establishing the entire polynomial identity. No hypergeometric identity is assumed.

## 2. Exact valuations; one unique leading summand
Write n=2m+δ. Reindex the expansion via j=m−r, 0≤r≤m, so
  F_n(z)=Σ_{r=0}^m T_r,
  T_r=z^{m−r}(1+z)^{2r+δ}(3m+δ−r)! / [((m−r)!)³ (2r+δ)!].
Let h=ν₃(1+z)≥1, finite since z≠−1. Because z≡−1 mod3, ν₃(z)=0. Recall Legendre's factorial formula ν₃(a!)=(a−s₃(a))/2, and the elementary subadditivity s₃(a+b)≤s₃(a)+s₃(b) for nonnegative integers (each ternary carry replaces digit sum 3 by 1 and decreases the total by 2). Also s₃(3a)=s₃(a), and s₃(a)≤a.

For the multinomial Γ(n,m−r), Legendre's formula yields exactly
  ν₃(Γ)= [3s₃(m−r)+s₃(2r+δ)−s₃(3m+δ−r)]/2.
Since 3m+δ−r = 3(m−r)+(2r+δ), digit-sum subadditivity implies
  ν₃(Γ) ≥ s₃(m−r).
For r=0 we have s₃(3m+δ)=s₃(m)+δ and s₃(δ)=δ, giving equality ν₃(Γ)=s₃(m). The leading term T₀ is nonzero and therefore has exact finite valuation
  v := s₃(m)+δ h.
For r≥1 we obtain
  ν₃(T_r) ≥ (2r+δ)h+s₃(m−r)
           ≥ δh+s₃(m)+2rh−s₃(r)
           ≥ v+r
           > v,
because s₃(m)≤s₃(m−r)+s₃(r), h≥1, and s₃(r)≤r. Consequently dividing every summand by 3^v gives a sum with exactly one nonzero residue modulo 3, from T₀. It follows that F_n(z) is nonzero and its valuation is exactly v. This argument is valid for signed integral z as well; no cancellation can affect the unique leading residue.

At z=−1 the polynomial identity shows directly that all summands vanish unless 2r+δ=0. For δ=0 there is precisely r=0, giving (-1)^m (3m)!/(m!)³; for δ=1 all terms vanish (including n=1). This proves the exceptional case separately; the even valuation is s₃(m), the odd valuation is undefined as a finite integer (or +∞ convention).

## 3. Literal source formula and stronger unified result
Take z=2, h=ν₃(3)=1, hence ν₃(A(n))=s₃(m)+δ.
- For even n=2m, n≢−1 mod6 and floor((n+1)/2)=m, exactly the source's second branch.
- For odd n=2m+1 with n≡−1 mod6, m≡2 mod3; source first branch is s₃(m)+1, exactly obtained.
- For odd n≡1 or 3 mod6, m≡0 or 1 mod3. Adding 1 to m changes its last ternary digit without carrying, so s₃(floor((n+1)/2))=s₃(m+1)=s₃(m)+1. This is the source's second branch.
- n=0: A(0)=1, s₃(0)=0. All domains covered.
This is the literal conjecture, not a modified variant. It is proved affirmatively in full. The general z theorem is a strictly broader consequence without extra KPI.

A related exact congruence is obtained automatically: if 3^v divides F_n(z), with v as above, then F_n(z)/3^v ≡ z^m ((1+z)/3^h)^δ Γ(n,m)/3^{s₃(m)} (mod3), a nonzero residue. Again, this is a consequence rather than an extra open-problem count.

## 4. Prior work and scope accounting
Primary arXiv version history lists only v1 (May13 2025) as of this lookup; explicit Conjecture 2 remains in §2. The author [Shallit's publication page](https://cs.uwaterloo.ca/~shallit/papers.html) still links the same arXiv preprint, no correction/solution noted in retrieved listing. The exact source sum is [OEIS A206178](https://oeis.org/A206178), created in 2012, with recurrence and a limited old mod-9 formula, not the complete digit-sum valuation in the indexed results. [OEIS internal revision](https://oeis.org/A206178/internal) retrieved via indexed search; direct open failed. Searches of exact arXiv ID, all-author surname pair, weighted Franel terminology, exact A206178, ternary valuation/digit sum, and cross-index A206178 at LeftToSolve, Thesis, and GitHub found no prior proof of this exact conjecture. The general polynomial identity, Vandermonde, Legendre factorial formula, and classical Dixon evaluation are standard mathematics; we do not claim those individually as new. Our contribution is the exact valuation dominance and the resulting full resolution of the published conjecture, plus general z extension. Bounded search does not prove absolute worldwide priority.

Protected library: root exact org PR searches arXiv 2505.08935, weighted Franel, Franel conjecture, Alekseyev Amdeberhan and A206178 returned no hits; native/source tree names hit only unrelated Alekseyev graph/halving or Amdeberhan necklace work. No duplicate known after root library inspection. Independent content audit remains required before first-solve status / normal merge.

## 5. Exact replay
Matching JS uses BigInt only. It independently computes the literal original weighted sum n=0..2000 (2001 panels, 2,003,001 summand evaluations modulo appropriate exact 3-powers), tests all polynomial coefficients through n=100 (5151 coefficients, 89,726 expansion terms), verifies exact signed integral z≡−1 mod3 for z∈[−28,29] except −1, n≤100 (1919 general panels, 49,419 term dominance checks), and checks all 101 Dixon special values through n=100. All checks PASS. Arithmetic replay is corroboration only; the proof is analytic and unconditional, not dependent on finite enumeration. No native Lean status yet.
